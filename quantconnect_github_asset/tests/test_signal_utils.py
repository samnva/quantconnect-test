from src.signal_utils import (
    breakout_above_recent_high,
    in_regular_us_session,
    pullback_to_level,
    reward_risk_ratio,
    rolling_high,
)



def test_rolling_high_basic():
    values = [1, 2, 3, 2, 5, 4]
    assert rolling_high(values, 3) == 5



def test_breakout_above_recent_high_true():
    values = [100, 101, 102, 103, 104]
    assert breakout_above_recent_high(105, values, 5) is True



def test_breakout_above_recent_high_false():
    values = [100, 101, 102, 103, 104]
    assert breakout_above_recent_high(103, values, 5) is False



def test_pullback_to_level_true():
    assert pullback_to_level(close=100.2, reference_level=100.0, tolerance=0.003) is True



def test_pullback_to_level_false():
    assert pullback_to_level(close=101.0, reference_level=100.0, tolerance=0.003) is False



def test_regular_session_boundaries():
    assert in_regular_us_session(9, 30) is True
    assert in_regular_us_session(16, 0) is True
    assert in_regular_us_session(9, 29) is False



def test_reward_risk_ratio():
    assert reward_risk_ratio(entry=100, stop=99, target=102) == 2.0
