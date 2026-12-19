"""HTTP API: fee quotes for the merchant app."""
from __future__ import annotations

from fastapi import FastAPI, HTTPException

from .fees import compute_fee

app = FastAPI(title="Pravah payouts (lite)")


@app.get("/fees/quote")
def fee_quote(amount_paise: int, method: str) -> dict:
    try:
        fee = compute_fee(amount_paise, method)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    return {
        "amount_paise": fee.amount_paise,
        "mdr_paise": fee.mdr_paise,
        "gst_paise": fee.gst_paise,
        "net_paise": fee.net_paise,
    }
