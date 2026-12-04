---
id: api/api-errors-and-pagination
title: API error format, pagination and idempotency
category: api
updated: 2026-11-12
---
# API error format, pagination and idempotency

This article covers three behaviors that every Relay API integration needs to handle well: how errors are reported, how to page through long lists, and how to retry POST requests safely. All examples use the base URL `https://api.relayapp.com/v2` with a bearer token in the `Authorization` header.

## Error responses

When a request fails, the API returns a non-2xx HTTP status and a JSON body in this shape:

```
{"error": {"code": "...", "message": "...", "request_id": "..."}}
```

| Field | Description |
|---|---|
| code | A stable identifier such as RLY-RATE-429 that your code can branch on |
| message | A human-readable explanation |
| request_id | A unique ID for the request |

Always log the `request_id`. When you email support@relayapp.com about an API problem, include it so the team can find the exact request.

### Codes you may see

| Code | Meaning |
|---|---|
| RLY-AUTH-401 | Session or token expired |
| RLY-AUTH-403 | IP not allowed (Enterprise IP allowlist) |
| RLY-RATE-429 | Rate limited; wait the `Retry-After` seconds |
| RLY-FILE-413 | File too large for your plan |
| RLY-FILE-507 | Storage full |
| RLY-SYNC-503 | Sync service unavailable; retry in a minute |
| RLY-WS-404 | Workspace not found |

Treat 429 and 503-type errors as retryable with backoff, and treat authorization errors as needing a new token or different scopes.

## Pagination

List endpoints use cursor-based pagination. This keeps results stable even if items are added while you are paging.

### Parameters

- `limit`: the number of items per page. The default is 25 and the maximum is 100.
- `cursor`: the value from the previous response's `next_cursor`.

### How to page through results

1. Make the first request with the `limit` you want, for example 100.
2. Read the items from the response.
3. If the response contains a `next_cursor`, send the next request with that value as the cursor.
4. Repeat until no `next_cursor` is returned.

Never construct or modify cursors yourself; treat them as opaque strings. Using the maximum page size of 100 reduces the number of calls and helps you stay inside your per-minute rate limit (Free 60, Team 300, Business 1,200, Enterprise 6,000).

## Idempotency

Network failures can leave you unsure whether a POST succeeded. To retry safely, send an `Idempotency-Key` header with a unique value, such as a UUID, on each logical operation. If you repeat the request with the same key, Relay returns the original result instead of creating a second message or task. Keys are remembered for 24 hours, so retries after that window are treated as new requests.

### Tips

- Generate the key once per operation, not once per attempt.
- Reuse it for every retry of that operation.
- Use a different key for a different operation.

## Plan notes

The error format, pagination and idempotency behave identically on all plans. Only rate limits differ by plan. Support response times also vary: email replies within 3 business days on Free and 1 business day on Team, and a first response within 4 hours for Business.

## Related

- API authentication
- Rate limits
- Outgoing webhooks
- Error code reference
- Incoming webhooks

## FAQ

**What is the largest page I can request?** 100 items.

**How long are idempotency keys remembered?** 24 hours.

**What should I send to support?** The `request_id` from the error response and the time of the request.
