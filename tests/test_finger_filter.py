import pytest

from finger_filter import FingerFilter


def test_first_point_passes_through():
    f = FingerFilter(5.0)
    assert f((10, 20)) == (10.0, 20.0)


def test_jitter_within_deadzone_is_ignored():
    f = FingerFilter(5.0)
    f((10, 20))
    assert f((12, 20)) == (10.0, 20.0)
    assert f((10, 24)) == (10.0, 20.0)
    assert f((13, 23)) == (10.0, 20.0)  # 位移约 4.24 < 5


def test_movement_beyond_deadzone_is_damped():
    f = FingerFilter(5.0)
    f((0, 0))
    out = f((20, 0))  # 20px，扣掉死区 5px
    assert out == pytest.approx((15.0, 0.0))


def test_small_steps_do_not_accumulate_jitter():
    f = FingerFilter(5.0)
    f((0, 0))
    last = (0.0, 0.0)
    for i in range(1, 6):  # 每步 1px，均 < 5
        assert f((i, 0)) == last


def test_reset_and_none():
    f = FingerFilter(5.0)
    f((10, 10))
    assert f(None) is None
    # 重置后第一个点直接透传
    assert f((100, 100)) == (100.0, 100.0)
