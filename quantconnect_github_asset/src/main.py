from AlgorithmImports import *


class MarketStructureResearchStarter(QCAlgorithm):
    """QuantConnect-ready starter algorithm.

    Goal:
        Provide a clean, readable scaffold for translating market-structure style
        discretionary concepts into objective backtest rules.

    Current logic:
        - Trade SPY on hourly bars
        - Fast EMA trend filter above slow EMA
        - Breakout above recent rolling high
        - Enter on a pullback toward fast EMA after breakout
        - Fixed stop-loss and take-profit exits

    This is a research asset, not a claim of durable alpha.
    """

    def Initialize(self):
        self.SetStartDate(2022, 1, 1)
        self.SetEndDate(2025, 1, 1)
        self.SetCash(100000)

        self.symbol = self.AddEquity("SPY", Resolution.Hour).Symbol

        # Parameters for easy tuning in QuantConnect.
        self.fast_period = int(self.GetParameter("fast_period") or 20)
        self.slow_period = int(self.GetParameter("slow_period") or 50)
        self.breakout_lookback = int(self.GetParameter("breakout_lookback") or 20)
        self.pullback_tolerance = float(self.GetParameter("pullback_tolerance") or 0.003)
        self.stop_loss_pct = float(self.GetParameter("stop_loss_pct") or 0.01)
        self.take_profit_pct = float(self.GetParameter("take_profit_pct") or 0.02)
        self.position_size = float(self.GetParameter("position_size") or 0.20)

        self.fast = self.EMA(self.symbol, self.fast_period, Resolution.Hour)
        self.slow = self.EMA(self.symbol, self.slow_period, Resolution.Hour)
        self.high_window = RollingWindow[float](self.breakout_lookback + 1)

        history = self.History(self.symbol, self.breakout_lookback + self.slow_period + 5, Resolution.Hour)
        if not history.empty:
            for time, row in history.loc[self.symbol].iterrows():
                self.high_window.Add(float(row["high"]))

        self.entry_ticket = None
        self.stop_ticket = None
        self.target_ticket = None

        self.last_breakout_bar = None
        self.breakout_memory_bars = 5

        self.SetWarmUp(self.slow_period)

    def OnData(self, data: Slice):
        if self.IsWarmingUp:
            return

        bar = data.Bars.get(self.symbol)
        if bar is None:
            return

        self.high_window.Add(float(bar.High))
        if not self.high_window.IsReady:
            return

        if self.Portfolio[self.symbol].Invested:
            return

        fast_ready = self.fast.IsReady
        slow_ready = self.slow.IsReady
        if not (fast_ready and slow_ready):
            return

        price = float(bar.Close)
        fast = float(self.fast.Current.Value)
        slow = float(self.slow.Current.Value)

        trend_ok = fast > slow
        prior_highs = [self.high_window[i] for i in range(1, self.breakout_lookback + 1)]
        recent_high = max(prior_highs)

        breakout = price > recent_high
        if breakout and trend_ok:
            self.last_breakout_bar = self.Time
            return

        recent_breakout = (
            self.last_breakout_bar is not None
            and (self.Time - self.last_breakout_bar).total_seconds() <= self.breakout_memory_bars * 3600
        )

        pullback_ok = abs(price - fast) / fast <= self.pullback_tolerance
        entry_ok = trend_ok and recent_breakout and pullback_ok and price > slow

        if entry_ok:
            quantity = self.CalculateOrderQuantity(self.symbol, self.position_size)
            if quantity == 0:
                return

            self.entry_ticket = self.MarketOrder(self.symbol, quantity, tag="Long entry: breakout pullback")

            stop_price = price * (1 - self.stop_loss_pct)
            target_price = price * (1 + self.take_profit_pct)

            self.stop_ticket = self.StopMarketOrder(self.symbol, -quantity, stop_price, tag="Protective stop")
            self.target_ticket = self.LimitOrder(self.symbol, -quantity, target_price, tag="Take profit")

            self.Debug(
                f"ENTRY | Time={self.Time} Price={price:.2f} FastEMA={fast:.2f} SlowEMA={slow:.2f}"
            )

    def OnOrderEvent(self, orderEvent: OrderEvent):
        if orderEvent.Status != OrderStatus.Filled:
            return

        order = self.Transactions.GetOrderById(orderEvent.OrderId)
        if order is None:
            return

        if self.stop_ticket and orderEvent.OrderId == self.stop_ticket.OrderId:
            if self.target_ticket:
                self.target_ticket.Cancel("Stop filled")
            self.last_breakout_bar = None

        elif self.target_ticket and orderEvent.OrderId == self.target_ticket.OrderId:
            if self.stop_ticket:
                self.stop_ticket.Cancel("Target filled")
            self.last_breakout_bar = None
