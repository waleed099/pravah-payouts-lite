# Payouts runbook

## Morning payout file

1. The settlement job builds the payout file at 06:00 IST.
2. Check the job summary in the ops dashboard: the total must match the day's settled amount.
3. If the bank SFTP upload fails, the job retries three times, five minutes apart.
