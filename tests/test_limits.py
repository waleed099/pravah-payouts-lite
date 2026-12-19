import pytest

from payouts.limits import RUPEE, can_pay, remaining_today


def test_remaining_for_basic_tier():
    assert remaining_today("basic", 20_000 * RUPEE) == 30_000 * RUPEE


def test_remaining_never_negative():
    assert remaining_today("basic", 60_000 * RUPEE) == 0


def test_can_pay_exact_limit():
    assert can_pay("verified", 0, 500_000 * RUPEE)
    assert not can_pay("verified", 0, 500_000 * RUPEE + 1)


def test_cannot_exceed_limit():
    assert not can_pay("basic", 49_999 * RUPEE, 2 * RUPEE)


def test_zero_amount_rejected():
    assert not can_pay("basic", 0, 0)


def test_unknown_tier():
    with pytest.raises(ValueError):
        remaining_today("gold", 0)


def test_can_pay_unknown_tier_raises():
    with pytest.raises(ValueError):
        can_pay("gold", 0, 100)
