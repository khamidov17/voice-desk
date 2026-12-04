---
id: integrations/incoming-webhooks
title: Post messages into a channel with incoming webhooks
category: integrations
updated: 2026-11-02
---
# Post messages into a channel with incoming webhooks

An incoming webhook gives you a private URL that accepts an HTTP request and turns it into a message in a Relay channel. It is the simplest way to send alerts from build systems, monitoring tools, scripts or forms into a channel. Incoming webhooks are available on all plans, including Free.

Note that this article is about sending data into Relay. If you want Relay to notify your own server when something happens in Relay, see the Outgoing webhooks article in the API section.

## Create an incoming webhook

You must be able to manage the channel, and the channel must exist before you start.

1. Open the channel where messages should appear.
2. Open the channel settings.
3. Select Integrations, then "Incoming webhook".
4. Click "Add webhook" and give it a name, such as "Deploy alerts".
5. Click "Create". Relay shows the webhook URL.
6. Copy the URL and store it securely.

Each webhook is tied to one channel. To post into several channels, create one webhook per channel.

## Send a message

Send an HTTP POST request with a JSON body to the webhook URL. The simplest payload is a single `text` field:

```
curl -X POST -H "Content-Type: application/json" \
  -d '{"text": "Deploy finished successfully"}' \
  <your webhook URL>
```

The message appears in the channel under the webhook's name.

## Limits

| Limit | Value |
|---|---|
| Message rate | 1 message per second per webhook |
| Payload text length | 4,000 characters |
| Webhooks | Counted as integrations: up to 5 on Free, unlimited on Team and above |

The general Relay limit for a typed message is 10,000 characters, but webhook payload text is capped at 4,000 characters, so split longer content into several messages. Because webhooks are limited to 1 message per second, space out bursts of alerts or combine them into one message.

## Security

- Treat the webhook URL like a password. Anyone who has it can post into the channel.
- If a URL is exposed, open the channel's incoming webhook settings, delete the webhook and create a new one.
- Relay never asks you to share a webhook URL by email or chat.

Admins on Business and Enterprise plans can see integration installs in the audit log.

## Incoming versus outgoing webhooks

| | Incoming webhook | Outgoing webhook |
|---|---|---|
| Direction | Your system sends to Relay | Relay sends to your system |
| Set up in | Channel settings > Integrations | API / developer settings |
| Purpose | Post a message | Notify about events like message.created |
| Plans | All | See the Outgoing webhooks article |

## Frequently asked questions

**Can a webhook create tasks?** No. Incoming webhooks post messages. To create tasks from outside Relay, use Zapier (Team and above) or the API.

**What happens if I send faster than 1 message per second?** Requests above the limit are rejected; slow down and retry.

**Do webhooks count against my integration limit on Free?** Yes. Free workspaces can have up to 5 integrations in total.

## Related

- Outgoing webhooks
- Zapier
- GitHub integration
- API authentication
