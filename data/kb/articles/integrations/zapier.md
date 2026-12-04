---
id: integrations/zapier
title: Automate workflows with Zapier
category: integrations
updated: 2026-10-05
---
# Automate workflows with Zapier

Zapier connects Relay to thousands of other apps without code. You build a "Zap" in Zapier that starts with an event in one app and performs an action in another. The Zapier integration is available on Team, Business and Enterprise plans.

## Triggers and actions

Relay exposes three triggers and two actions to Zapier.

| Type | Name | What it does |
|---|---|---|
| Trigger | New Message | Fires when a message is posted in a channel you choose |
| Trigger | New Task | Fires when a task is created in a project you choose |
| Trigger | Task Completed | Fires when a task is marked done |
| Action | Send Message | Posts a message to a Relay channel |
| Action | Create Task | Creates a task in a Relay project |

### Example ideas

- When a form is submitted in another tool, use Create Task to add a task to your intake project.
- When a task is completed in Relay, use a Zapier step to add a row to a spreadsheet.
- When a new message appears in a support channel, forward a summary to another app.

## Connect Relay to Zapier

1. In Zapier, create a new Zap and search for Relay when choosing an app.
2. Choose a trigger or action and click "Sign in to Relay".
3. Enter your workspace address, for example `<slug>.relayapp.com`.
4. Approve the permissions request in Relay. Zapier receives access based on the member who signs in, so use an account that can see the channels and projects you need.
5. Select the channel or project, then use "Test trigger" or "Test action" to confirm it works.
6. Turn the Zap on.

## Permissions and limits

Zapier acts as the Relay member who connected the account. It can only read and write what that member can access. For automated flows it is a good idea to connect with a dedicated service account so a Zap does not break when a person leaves the workspace or is deactivated.

Actions made through Zapier use the Relay API, so they count against API rate limits for the token in use. Per minute, per token: Team 300 requests, Business 1,200 and Enterprise 6,000. If a Zap is rate limited the response is HTTP 429 with code RLY-RATE-429.

Zapier steps are separate from Relay's own automation rules. Zapier usage is governed by your Zapier plan, while Relay automations count against the monthly run limit of your workspace (1,000 on Team, 10,000 on Business, 100,000 on Enterprise).

## Zapier or Relay automations?

| Situation | Use |
|---|---|
| Both sides of the flow are inside Relay | Relay Automations |
| You need to reach an outside app | Zapier |
| You are building a custom integration with code | Incoming webhooks or the API |

## Disconnecting

To remove access, open Zapier's Connections page and delete the Relay connection. Zaps that rely on it will stop running until you reconnect.

## Frequently asked questions

**Is Zapier available on Free?** No. It requires Team or above.

**Can Zapier read direct messages?** Only what the connected member can access.

**Where do I send messages without Zapier?** Use an incoming webhook if you only need to post into a channel.

## Related

- Incoming webhooks
- Automations
- Create tasks
- Rate limits
