---
id: troubleshooting/error-code-reference
title: Relay error code reference
category: troubleshooting
updated: 2026-10-02
---
# Relay error code reference

Relay shows short error codes in the app and returns them from the API. Each code starts with RLY, followed by the area it comes from (AUTH, SSO, BILL, FILE, SYNC, RATE or WS) and a number. This reference lists every code, what it means, and the first thing to try. When you contact support@relayapp.com, quote the exact code; for API calls, also include the `request_id` from the response.

## Full code list

| Code | Meaning | What to do |
|---|---|---|
| RLY-AUTH-401 | Session expired | Sign in again. Web sessions last 30 days, mobile 90 days |
| RLY-AUTH-403 | IP not allowed | Connect from an approved network; ask an Owner to update the IP allowlist (Enterprise) |
| RLY-AUTH-423 | Account locked | Wait 15 minutes after 10 failed sign-in attempts |
| RLY-SSO-1002 | SAML clock skew | Sync clocks; skew over 5 minutes fails |
| RLY-SSO-1007 | Domain not verified | Add the `relay-verify=<token>` DNS TXT record and wait for propagation, up to 48 hours |
| RLY-BILL-402 | Payment declined | Update the card under Billing > Payment method |
| RLY-BILL-409 | Seat count lower than active members | Raise the seat count or deactivate members |
| RLY-FILE-413 | File too large | Compress the file or upgrade; limits are per plan |
| RLY-FILE-507 | Storage full | Delete files or upgrade for more storage |
| RLY-SYNC-503 | Sync service unavailable | Retry in a minute and check status.relayapp.com |
| RLY-RATE-429 | Rate limited | Wait for the `Retry-After` seconds, then retry |
| RLY-WS-404 | Workspace URL not found | Check the slug spelling |

## Sign-in and access codes

### RLY-AUTH-401, RLY-AUTH-403 and RLY-AUTH-423

RLY-AUTH-401 means your session has ended. Web sessions last 30 days by default, and Business and Enterprise admins can change that between 1 hour and 90 days. RLY-AUTH-403 appears only on Enterprise workspaces that use an IP allowlist (up to 100 CIDR ranges). RLY-AUTH-423 is the 15-minute lock after 10 failed attempts. See the article on signing in for step-by-step help.

### RLY-SSO-1002 and RLY-SSO-1007

These two codes appear during SAML single sign-on, which is available on Business and Enterprise. Clock skew over 5 minutes between your identity provider and Relay causes RLY-SSO-1002. If the email domain has not been verified with the DNS TXT record, you get RLY-SSO-1007. Only an Owner or Admin can resolve either one.

## Billing codes

RLY-BILL-402 means the card was declined. Relay retries automatically 1, 3 and 5 days after the first failure. If the payment is still unpaid 7 days after the first failure, the workspace becomes read-only, and at 30 days it moves to the Free plan. RLY-BILL-409 appears when you try to set a seat count lower than the number of active members. Deactivated members and guests do not use seats. Only Owners and Billing Admins can see the billing pages.

## File codes

RLY-FILE-413 means the file exceeds your plan's maximum file size:

| Plan | Max file size | Storage |
|---|---|---|
| Free | 25 MB | 5 GB per workspace |
| Team | 250 MB | 20 GB per member (pooled) |
| Business | 2 GB | 50 GB per member (pooled) |
| Enterprise | 5 GB | 100 GB per member (pooled) |

RLY-FILE-507 means the workspace storage is full. On a Free plan that has been downgraded from a paid plan, uploads stay blocked until usage drops below 5 GB.

## Sync, rate limit and workspace codes

RLY-SYNC-503 means the sync service is temporarily unavailable. Wait a minute, retry, and check status.relayapp.com for incidents. RLY-RATE-429 is returned with HTTP status 429 when an API token goes over its per-minute limit: Free 60, Team 300, Business 1,200 and Enterprise 6,000 requests. The `Retry-After` header tells you how many seconds to wait. RLY-WS-404 means the workspace URL was not found.

## Related

- Can't sign in to Relay
- Sync problems
- Slow performance
- Rate limits
- API errors and pagination
- Failed payments

## FAQ

**Where do I find the request ID?** In the JSON error body returned by the API, in the `request_id` field.

**Does Relay ever ask for my password to fix an error?** No. Relay never asks for passwords by email or chat.
