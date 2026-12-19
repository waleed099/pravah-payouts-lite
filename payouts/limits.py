"""Daily payout limits per merchant KYC tier, in paise."""
from __future__ import annotations

RUPEE = 100  # paise in one rupee

DAILY_LIMIT_PAISE: dict[str, int] = {
    "basic": 50_000 * RUPEE,      # Rs 50,000 per day
    "verified": 500_000 * RUPEE,  # Rs 5,00,000 per day
}


def remaining_today(tier: str, paid_today_paise: int) -> int:
    if tier not in DAILY_LIMIT_PAISE:
        raise ValueError(f"unknown KYC tier: {tier}")
    if paid_today_paise < 0:
        raise ValueError("paid amount must not be negative")
    return max(DAILY_LIMIT_PAISE[tier] - paid_today_paise, 0)


def can_pay(tier: str, paid_today_paise: int, amount_paise: int) -> bool:
    """True if `amount_paise` fits in what is left of today's limit.

    Non-positive amounts are never payable. Raises ValueError for an unknown KYC tier, like
    remaining_today(): callers must not treat an unknown tier as "limit exceeded".
    """
    if amount_paise <= 0:
        return False
    return amount_paise <= remaining_today(tier, paid_today_paise)
