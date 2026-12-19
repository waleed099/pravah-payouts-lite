# pravah-payouts-lite

A small, fictional payouts service used as the **target repository** for Shipyard (Codebasics
Assignment 3). It computes merchant fees (MDR + GST, in paise), T+1 settlement dates and payout
splits, and looks up merchants.

| Path | What |
|---|---|
| `payouts/fees.py` | MDR and GST, rounded half up to the paisa |
| `payouts/settlement.py` | T+1 business-day settlement, payout splits |
| `payouts/merchants.py` | SQLite merchant lookups |
| `payouts/auth/` | Partner API key checks (**protected path**) |
| `migrations/` | Database schema (**protected path**) |
| `.shipyard/` | Shipyard policy and allowed labels (**protected path**) |

```bash
pip install -r requirements.txt -r requirements-dev.txt
ruff check . && pytest -q
```

CI (`.github/workflows/ci.yml`) runs `lint` and `test` as separate jobs.

All companies, merchants and keys here are fictional.

## Shipyard

[Shipyard](https://github.com/YOUR_USER/shipyard) reviews and triages every PR here through its GitHub
App, under the rules in `.shipyard/policy.yaml` on `main`. Create the labels once with
`python scripts/create_labels.py` (needs the GitHub CLI, signed in as you).
