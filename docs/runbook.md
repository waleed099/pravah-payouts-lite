# Payouts runbook

## Morning payout file

1. The settlement job builds the payout file at 06:00 IST.
2. Check the job summary in the ops dashboard: the total must match the day's settled amount.
3. If the bank SFTP upload fails, the job retries three times, five minutes apart.

## When all three retries fail

1. Page the payouts on-call engineer.
2. Download the payout file from the job artefacts and check its row count against the job summary.
3. Upload the file by hand through the bank's portal, then mark the batch as `manually_sent`.
4. Post the batch ID and upload time in #payouts-ops.
