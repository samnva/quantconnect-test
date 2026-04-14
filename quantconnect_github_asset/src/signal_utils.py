"""Utility functions for turning discretionary market structure concepts into
simple, testable rule-based conditions.

These functions are intentionally minimal. They are designed for research
clarity, not production complexity.
"""

from __future__ import annotations

from typing import Iterable, Sequence


def rolling_high(values: Sequence[float], lookback: int) -> float:
    """Return the rolling high over the trailing lookback window.

    Args:
        values: Ordered price series.
        lookback: Number of trailing observations to inspect.

    Returns:
        Highest value in the trailing window.

    Raises:
        ValueError: If lookback is invalid or too large.
    """
    if lookback <= 0:
        raise ValueError("lookback must be positive")
    if len(values) < lookback:
        raise ValueError("not enough values for requested lookback")
    return max(values[-lookback:])



def breakout_above_recent_high(close: float, historical_values: Sequence[float], lookback: int) -> bool:
    """Check whether current close breaks above the prior rolling high.

    The current close is compared to the recent high of the trailing series.
    Pass in historical values that do not already include the current close.
    """
    recent_high = rolling_high(historical_values, lookback)
    return close > recent_high



def pullback_to_level(close: float, reference_level: float, tolerance: float = 0.0025) -> bool:
    """Check whether price has pulled back close to a reference level.

    Args:
        close: Current close.
        reference_level: Level of interest, such as an EMA.
        tolerance: Relative tolerance as a fraction.
    """
    if reference_level <= 0:
        raise ValueError("reference_level must be positive")
    if tolerance < 0:
        raise ValueError("tolerance must be non-negative")

    relative_distance = abs(close - reference_level) / reference_level
    return relative_distance <= tolerance



def in_regular_us_session(hour: int, minute: int) -> bool:
    """Approximate regular U.S. cash equity session in New York time.

    Session used: 09:30 to 16:00.
    """
    total_minutes = hour * 60 + minute
    return 570 <= total_minutes <= 960



def reward_risk_ratio(entry: float, stop: float, target: float) -> float:
    """Compute reward/risk ratio for a long trade."""
    risk = entry - stop
    reward = target - entry
    if risk <= 0:
        raise ValueError("stop must be below entry for long trade")
    return reward / risk
