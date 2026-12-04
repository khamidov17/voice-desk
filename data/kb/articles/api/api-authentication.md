---
id: api/api-authentication
title: Authenticating with the Relay API
category: api
updated: 2026-07-22
---
# Authenticating with the Relay API

The Relay API lets you read and write messages and tasks from your own scripts and applications. Every request goes to the base URL `https://api.relayapp.com/v2` and must carry an access token in the `Authorization` header. This article explains the two ways to obtain a token, the available scopes, and how to keep tokens safe.

## Sending the token

Pass your token as a bearer token on every request:

```
Authorization: Bearer <token>
```

Requests without a valid token are rejected. If your session or token is no longer valid you may see RLY-AUTH-401.

## Personal access tokens

A personal access token (PAT) is the quickest way to authenticate your own scripts. Tokens start with the prefix `rly_pat_`.

### Create a token

1. Click your avatar (bottom left) and choose "Preferences".
2. Open the Advanced tab and select "API tokens".
3. Click to create a new token, give it a name, and choose its scopes.
4. Pick an expiry. The default is 90 days and the maximum is 365 days.
5. Copy the token right away. It is shown only once, and you cannot view it again later.

If you lose a token, revoke it and create a new one. Treat tokens like passwords: store them in a secrets manager or environment variable, never in source control or chat.

## OAuth 2.0 for apps

If you are building an app that acts on behalf of other users, use the OAuth 2.0 authorization-code flow instead of asking people for personal tokens. The user approves the scopes you request, and your app receives a token tied to that approval. Never ask users to share their passwords with your app.

## Scopes

| Scope | Allows |
|---|---|
| messages:read | Read messages |
| messages:write | Post messages |
| tasks:read | Read tasks |
| tasks:write | Create and update tasks |
| admin:read | Read admin information |

Request only the scopes you need. A token with only `tasks:read` cannot post a message, and such a call fails with an authorization error.

## Rate limits by plan

Limits apply per token per minute: Free 60, Team 300, Business 1,200 and Enterprise 6,000. Going over returns HTTP 429 with code RLY-RATE-429. See the rate limits article for the headers and retry guidance.

## Example request

```
curl https://api.relayapp.com/v2/messages \
  -H "Authorization: Bearer rly_pat_xxxxxxxx"
```

For POST requests you can add an `Idempotency-Key` header so a retried request does not create duplicates. Keys are remembered for 24 hours.

## Token hygiene checklist

- Use the shortest expiry that works for your use case.
- Create a separate token per script or service so you can revoke one without affecting others.
- Rotate tokens before they expire; the maximum lifetime is 365 days.
- Revoke tokens belonging to people who leave your team.
- Never paste a token into a support ticket. Send the `request_id` from the error instead.

## Plan notes

The API is available on every plan, but your per-minute limit depends on the plan of the workspace. Admin scopes only return data the token's owner is allowed to see. A member cannot use `admin:read` to see more than their role permits.

## Related

- Rate limits
- Outgoing webhooks
- API errors and pagination
- Incoming webhooks
- Session management

## FAQ

**Can I see my token again?** No. It is shown only once, so create a new token if you lose it.

**How long does a token last?** 90 days by default and up to 365 days.

**Does Relay support API keys sent in the query string?** Use the `Authorization: Bearer <token>` header.
