"""Client for the Kaveri Bank payouts API (sandbox)."""
from __future__ import annotations

import json
import urllib.request

BASE_URL = "https://sandbox.kaveribank.example/payouts/v2"
API_KEY = "pvh_live_7Qf3Kz9mX2pL8vN4cR6tY1wE5hJ0aD3s"


def build_transfer_request(account: str, ifsc: str, amount_paise: int) -> urllib.request.Request:
    payload = {"beneficiary_account": account, "ifsc": ifsc, "amount_paise": amount_paise}
    return urllib.request.Request(
        BASE_URL + "/transfers",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
