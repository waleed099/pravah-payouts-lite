"""Merchant discount rate (MDR) and GST on each transaction, in integer paise."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

MDR_RATES: dict[str, Decimal] = {
    "upi": Decimal("0"),
    "debit_card": Decimal("0.0040"),
    "netbanking": Decimal("0.0120"),
    "credit_card": Decimal("0.0180"),
}
GST_RATE = Decimal("0.18")


@dataclass(frozen=True)
class FeeBreakdown:
    amount_paise: int
    mdr_paise: int
    gst_paise: int

    @property
    def total_fee_paise(self) -> int:
        return self.mdr_paise + self.gst_paise

    @property
    def net_paise(self) -> int:
        return self.amount_paise - self.total_fee_paise


def _round_paise(value: Decimal) -> int:
    """Round half up to a whole paisa (1.5 -> 2, 235.998 -> 236)."""
    return int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def late_settlement_penalty_paise(amount_paise: int, days_late: int) -> int:
    """Penalty we pay the merchant when settlement is late: 0.05% per day, capped at 2%."""
    if days_late <= 0:
        return 0
    if days_late > 10:
        rate = Decimal("0.02")
    else:
        rate = Decimal("0.0005") * days_late
    return _round_paise(Decimal(amount_paise) * rate)


def compute_fee(amount_paise: int, method: str) -> FeeBreakdown:
    if amount_paise < 0:
        raise ValueError("amount must not be negative")
    try:
        rate = MDR_RATES[method]
    except KeyError:
        raise ValueError(f"unknown payment method: {method}") from None
    mdr = _round_paise(Decimal(amount_paise) * rate)
    gst = _round_paise(Decimal(mdr) * GST_RATE)
    return FeeBreakdown(amount_paise=amount_paise, mdr_paise=mdr, gst_paise=gst)
