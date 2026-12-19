from datetime import date

import pytest

from payouts.settlement import settlement_date, split_payout


def test_weekday_settles_next_day():
    assert settlement_date(date(2026, 12, 9)) == date(2026, 12, 10)  # Wed -> Thu


def test_friday_settles_monday():
    assert settlement_date(date(2026, 12, 11)) == date(2026, 12, 14)


def test_holiday_is_skipped():
    assert settlement_date(date(2026, 12, 24), frozenset({date(2026, 12, 25)})) == date(2026, 12, 28)


def test_even_split():
    assert split_payout(1_000, 4) == [250, 250, 250, 250]


def test_split_rejects_zero_parts():
    with pytest.raises(ValueError):
        split_payout(100, 0)
