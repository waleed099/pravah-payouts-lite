from fastapi.testclient import TestClient

from payouts.api import app

client = TestClient(app)


def test_fee_quote():
    resp = client.get("/fees/quote", params={"amount_paise": 13_111, "method": "credit_card"})
    assert resp.status_code == 200
    assert resp.json()["mdr_paise"] == 236


def test_fee_quote_bad_method():
    assert client.get("/fees/quote", params={"amount_paise": 100, "method": "cash"}).status_code == 400
