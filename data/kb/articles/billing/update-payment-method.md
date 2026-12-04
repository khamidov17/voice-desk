---
id: billing/update-payment-method
title: Update or Replace Your Payment Method
category: billing
updated: 2026-10-05
---
# Update or Replace Your Payment Method

Keeping your payment method current prevents failed payments and the restrictions that follow them. This article shows how to add or replace a card, lists the payment methods Relay accepts and explains what to do if a card is declined.

## Accepted payment methods

| Method | Available for |
|---|---|
| Visa, Mastercard, American Express | All paid plans |
| ACH debit (US only) | Annual Business plans |
| Invoice or purchase order (net 30) | Enterprise, and annual Business with 50 or more seats |

You can pay in USD, EUR or GBP. Other card brands and SMS-based or wallet payments are not supported.

## Replace a card

Only Owners and Billing Admins can change payment details.

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Billing and select the Payment method tab.
3. Click "Replace payment method".
4. Enter the card number, expiry date, security code and billing postcode.
5. Save. Your bank may ask you to confirm the card.

The new card is used for the next charge. It does not trigger a new payment on its own, unless you are retrying an overdue payment (see below).

## Switch to ACH debit

ACH debit is available only for annual Business plans and only for US bank accounts. On the Payment method tab, choose "Add bank account" and follow the verification steps. If you pay by purchase order instead, contact billing@relayapp.com.

## When a payment fails

If a charge is declined, Relay shows error code RLY-BILL-402 (card declined). Owners and Billing Admins see a red banner in the app. Relay retries automatically 1, 3 and 5 days after the first failure. Updating your payment method during that time lets the next retry succeed. For the full timeline, see the failed payments article.

## Tips for avoiding declines

- Check the expiry date, since expired cards are the most common cause.
- Make sure your bank allows recurring online charges in the billing currency.
- Confirm there is enough available credit, especially when you add seats or pay an annual invoice.
- Use the billing contact on the Billing details tab so that receipts reach a monitored mailbox.

## Security

Relay never asks for card numbers or passwords by email or chat. Only enter payment details inside Settings & admin > Billing. Official emails come from notifications@mail.relayapp.com, and billing questions can go to billing@relayapp.com.

## FAQ

**Can I keep two cards on file?**
Each workspace has one active payment method at a time.

**Will changing the card change my billing date?**
No. Your billing cycle stays the same.

**Can a Member update the card?**
No. Only Owners and Billing Admins.

## Related

See also: Failed payments, Invoices and receipts, Change your plan, Refund policy, and Free trial.
