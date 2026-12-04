---
id: api/outgoing-webhooks
title: "Outgoing webhooks: events, signatures and retries"
category: api
updated: 2026-10-17
---
# Outgoing webhooks: events, signatures and retries

Outgoing webhooks let Relay notify your own server when something happens in a workspace, so you do not need to poll the API. Relay sends an HTTP POST with a JSON body to the URL you register. This article covers the available events, how to verify signatures, and how delivery retries work. If you want to post messages into a channel from another system, that is the opposite direction and is covered in the incoming webhooks article.

## Supported events

| Event | Sent when |
|---|---|
| message.created | A message is posted |
| task.created | A task is created |
| task.completed | A task is marked complete |
| member.joined | A new member joins the workspace |

## Delivery requirements

Your receiving endpoint must reply with a 2xx status within 10 seconds. If it takes longer or returns another status, the delivery counts as a failure. Do your heavy processing asynchronously: acknowledge the request first, then process the payload in a queue.

## Verifying the signature

Each request carries an `X-Relay-Signature` header. It is an HMAC-SHA256 of the raw request body, computed with your signing secret. To verify a delivery:

1. Read the raw body exactly as received, before any JSON parsing.
2. Compute HMAC-SHA256 of that body using your signing secret.
3. Compare the result with the `X-Relay-Signature` header using a constant-time comparison.
4. Reject the request if they do not match.

Keep the signing secret private, store it outside source control, and never log it. If a signature check keeps failing, confirm that you are hashing the raw body and using the right secret for that endpoint.

## Retries and automatic disabling

If a delivery fails, Relay retries it 5 times on this schedule:

| Attempt | Delay after previous failure |
|---|---|
| 1 | 1 minute |
| 2 | 5 minutes |
| 3 | 30 minutes |
| 4 | 2 hours |
| 5 | 12 hours |

After 50 consecutive failures, the endpoint is automatically disabled and Relay stops sending events to it. Fix the underlying problem, then re-enable the endpoint. Make your handler idempotent, because the same event may arrive more than once when a retry overlaps with a slow response.

## Best practices

- Respond quickly with a 2xx, then process in the background.
- Use HTTPS endpoints only.
- Deduplicate using identifiers in the payload.
- Monitor your endpoint health so you notice failures long before 50 accumulate.
- Use a staging endpoint to test before pointing production traffic at a new handler.

## Incoming versus outgoing webhooks

| | Incoming webhook | Outgoing webhook |
|---|---|---|
| Direction | Other system posts into Relay | Relay posts to your server |
| Set up at | Channel settings > Integrations > Incoming webhook | Developer configuration for your app |
| Limits | 1 message per second per webhook; 4,000 characters of text | 10-second response window; 50 consecutive failures disables |
| Plans | All plans | All plans |

On the Free plan, up to 5 integrations are allowed, so plan accordingly; Team, Business and Enterprise have unlimited integrations.

## Related

- Incoming webhooks
- API authentication
- Rate limits
- API errors and pagination
- Zapier

## FAQ

**Which algorithm signs the payload?** HMAC-SHA256 over the raw body.

**How many times does Relay retry?** 5 times, at 1 minute, 5 minutes, 30 minutes, 2 hours and 12 hours.

**What happens after 50 failures in a row?** The endpoint is automatically disabled.
