# Research Specification

## Project title

Market Structure Research Starter in QuantConnect LEAN

## Objective

Convert discretionary market structure concepts into explicit, testable rules that can be backtested and iterated systematically.

## Research question

Can a breakout-followed-by-pullback structure, filtered by trend, produce acceptable trade distributions after transaction costs and parameter variation?

## Edge hypothesis

A valid directional move often shows three stages:

1. directional trend context
2. structural breakout / displacement
3. pullback into a lower-risk re-entry zone

The hypothesis is that this sequence may capture continuation while avoiding low-quality impulsive entries.

## Initial proxy variables

- Trend context: `EMA(fast) > EMA(slow)`
- Structural breakout: close above rolling n-bar high
- Pullback: close returns within tolerance of fast EMA
- Risk: fixed stop and target percentages
- Universe: SPY to reduce complexity for first implementation
- Resolution: hourly

## Experimental design

### Baseline test

- Instrument: SPY
- Start: 2022-01-01
- End: 2025-01-01
- Resolution: Hour
- Long only

### Parameter ranges to test

- fast EMA: 10, 20, 30
- slow EMA: 40, 50, 80
- breakout lookback: 10, 20, 30
- pullback tolerance: 0.2%, 0.3%, 0.5%
- stop loss: 0.75%, 1.0%, 1.5%
- take profit: 1.5%, 2.0%, 3.0%

## Key evaluation metrics

Do not optimize for headline return alone.

Prioritize:

- max drawdown
- Sharpe ratio
- profit factor
- average trade expectancy
- total trades
- robustness across parameter changes
- degradation after friction assumptions

## Failure conditions

Reject or revise the idea if:

- returns rely on a very narrow parameter window
- results collapse after realistic slippage / fees
- trade count is too low for statistical confidence
- performance is concentrated in one short market regime

## Strong next extensions

1. Replace SPY with ES futures if the long-term focus is index trading.
2. Replace fixed exits with ATR-based exits.
3. Add market regime filter using volatility or breadth.
4. Add walk-forward analysis.
5. Add Monte Carlo resampling of trade outcomes.
6. Compare continuation entries versus fade entries after breakout.

## Institutional framing

This project should be treated as a **research environment**, not a signal marketing exercise.

The goal is to answer:

- is there an inefficiency?
- is it stable?
- is it tradable after costs?
- can it be scaled or generalized?
