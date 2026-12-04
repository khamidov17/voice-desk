---
id: api/rate-limits
title: API rate limits and handling 429 responses
category: api
updated: 2026-09-28
---
# API rate limits and handling 429 responses

To keep the Relay API reliable for everyone, each token is limited in how many requests it can make per minute. The limit depends on the plan of your workspace. This article lists the limits, explains the response headers, and shows how to back off correctly when you hit a limit.

## Limits per plan

Rate limits apply per token per minute.

| Plan | Requests per token per minute |
|---|---|
| Free | 60 |
| Team | 300 |
| Business | 1,200 |
| Enterprise | 6,000 |

Upgrading your workspace plan raises the limit for your tokens. For example, moving from Team to Business changes the limit from 300 to 1,200 requests per minute.

## Rate limit headers

Every API response includes headers that tell you where you stand:

| Header | Meaning |
|---|---|
| `X-RateLimit-Limit` | The maximum requests allowed in the current window |
| `X-RateLimit-Remaining` | How many requests you have left |
| `X-RateLimit-Reset` | When the window resets |

Read `X-RateLimit-Remaining` proactively and slow down before it reaches zero.

## What a 429 looks like

When you exceed the limit, the API returns HTTP status 429 with the error code RLY-RATE-429 and a `Retry-After` header giving the number of seconds to wait. The body follows the standard error format:

```
{"error": {"code": "RLY-RATE-429", "message": "...", "request_id": "..."}}
```

### How to handle it

1. Stop sending requests with that token.
2. Wait at least the number of seconds in `Retry-After`.
3. Retry the request. For POST requests, reuse the same `Idempotency-Key` so the retry does not duplicate work. Keys are remembered for 24 hours.
4. If you hit the limit repeatedly, add exponential backoff and spread requests over the minute.

## Reducing request volume

- Use pagination with the maximum `limit` of 100 instead of the default 25, which cuts the number of calls by up to four times when fetching large lists.
- Cache results that rarely change.
- Subscribe to outgoing webhooks (message.created, task.created, task.completed, member.joined) instead of polling.
- Use separate tokens for separate services so one busy script does not use up the budget of another.

## Other limits to know

| Feature | Limit |
|---|---|
| Incoming webhooks | 1 message per second per webhook, 4,000 characters of text |
| Message length | 10,000 characters |
| Page size | default 25, max 100 |

Automation runs are a separate quota from API calls: Team 1,000 per month, Business 10,000, Enterprise 100,000 per workspace, and none on Free.

## Plan notes

If your integration needs more throughput than your plan allows, upgrade the workspace or contact your account team. Enterprise customers have a named Customer Success Manager who can advise on high-volume usage.

## Related

- API authentication
- API errors and pagination
- Outgoing webhooks
- Incoming webhooks
- Error code reference

## FAQ

**Does the limit apply to the workspace or to each token?** Each token has its own per-minute limit.

**When does the counter reset?** Check the `X-RateLimit-Reset` header on any response.

**Do webhook deliveries count against my limit?** Webhook deliveries are sent by Relay to your endpoint and are not API requests made with your token.
