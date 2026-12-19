import json

from payouts.partners.kaveri_bank import build_transfer_request


def test_transfer_request_is_post_with_amount():
    req = build_transfer_request("000123456789", "KAVB0001234", 150_000)
    assert req.get_method() == "POST"
    assert json.loads(req.data)["amount_paise"] == 150_000
