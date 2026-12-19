from pathlib import Path

from payouts.sample_data import load_merchants

FIXTURE = Path(__file__).parent / "fixtures" / "merchants_sample.csv"


def test_fixture_loads():
    rows = load_merchants(FIXTURE)
    assert len(rows) == 450
    assert set(rows[0]) == {"merchant_id", "name", "city", "status"}
