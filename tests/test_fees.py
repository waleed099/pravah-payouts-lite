import pytest

from payouts.fees import compute_fee


def test_upi_is_free():
    fee = compute_fee(50_000, "upi")
    assert fee.mdr_paise == 0 and fee.gst_paise == 0


def test_credit_card_mdr_rounds_half_up():
    # 13,111 paise x 1.80% = 235.998 paise -> 236 paise, GST 18% of 236 = 42.48 -> 42
    fee = compute_fee(13_111, "credit_card")
    assert fee.mdr_paise == 236
    assert fee.gst_paise == 42


def test_netbanking_exact_half_rounds_up():
    # 125 paise x 1.20% = 1.5 paise -> 2 paise
    assert compute_fee(125, "netbanking").mdr_paise == 2


def test_net_amount():
    fee = compute_fee(10_000, "debit_card")  # 40 paise MDR, 7.2 -> 7 paise GST
    assert fee.net_paise == 10_000 - 40 - 7


def test_unknown_method_rejected():
    with pytest.raises(ValueError):
        compute_fee(100, "cash")
