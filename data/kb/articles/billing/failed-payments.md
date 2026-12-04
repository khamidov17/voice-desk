---
id: billing/failed-payments
title: Fix a Failed Payment
category: billing
updated: 2026-11-12
---
# Fix a Failed Payment

If Relay cannot collect a subscription payment, your workspace goes through a short sequence of retries and restrictions. This article explains the timeline, how to fix the problem and how to avoid losing access.

## What you will see

Owners and Billing Admins see a red banner in the app after the first failure. The error code for a declined card is RLY-BILL-402 (payment declined). Members do not see billing details, though they may notice restrictions later in the timeline.

## Timeline

| Day after first failure | What happens |
|---|---|
| Day 0 | Payment fails; red banner appears |
| Day 1 | Automatic retry |
| Day 3 | Automatic retry |
| Day 5 | Automatic retry |
| Day 7 | If still unpaid, the workspace becomes read-only |
| Day 30 | The workspace moves to Free |

Automatic retries run 1, 3 and 5 days after the first failure. If the payment succeeds at any point, the banner disappears and the workspace returns to normal.

### Read-only mode

At 7 days, the workspace becomes read-only. People can read messages and tasks, but they cannot post, upload or create tasks until the payment is resolved.

### Move to Free

At 30 days without payment, the workspace moves to Free, and the Free limits apply as described in the downgrade effects article. Messages older than 90 days become hidden and are kept for 60 days. Upgrading again within that window restores them.

## How to fix it

1. Click the workspace name and choose "Settings & admin" > Billing.
2. Open the Payment method tab.
3. Replace the card or correct its details.
4. Wait for the next automatic retry, or contact billing@relayapp.com to ask for an immediate retry.

## Common causes of RLY-BILL-402

- The card expired or was replaced by the bank.
- Insufficient funds or credit limit.
- The bank blocked a recurring or international charge.
- The card brand is not supported. Relay accepts Visa, Mastercard and American Express.
- The billing country or currency (USD, EUR or GBP) does not match what the card allows.

Contact your card issuer first if the card details look correct.

## Alternatives

Annual Business workspaces can use ACH debit (US only). Enterprise workspaces, and annual Business workspaces with 50 or more seats, can pay by invoice or purchase order with net 30 terms.

## FAQ

**Will I be charged twice after retries?**
No. If a retry succeeds, only one payment is collected. If you see a duplicate, it is refunded in full within 5 business days.

**Who gets the warning email?**
The billing contact, Owners and Billing Admins.

## Related

See also: Update your payment method, Invoices and receipts, Refund policy, Downgrade effects, and Cancel your subscription.
