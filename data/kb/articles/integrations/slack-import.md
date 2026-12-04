---
id: integrations/slack-import
title: Import your Slack history into Relay
category: integrations
updated: 2026-07-22
---
# Import your Slack history into Relay

If your team is moving from Slack, you can bring your conversation history with you. The Slack import reads the export ZIP that Slack produces and recreates channels and messages in Relay, with the original timestamps preserved. Slack import is available on Team, Business and Enterprise plans.

## What can be imported

What you can import depends on your plan.

| Plan | Public channels | Private channels | Direct messages |
|---|---|---|---|
| Free | No | No | No |
| Team | Yes | No | No |
| Business | Yes | Yes | Yes |
| Enterprise | Yes | Yes | Yes |

Imported messages keep their original timestamps, so conversations appear in the same order and at the same times as in Slack. Members are matched to Relay accounts by email address.

## Prepare your export

1. In Slack, an owner or admin requests an export of the workspace data. Slack produces a ZIP file.
2. Download the ZIP. The file can be up to 10 GB.
3. Make sure the people in the export have, or will have, Relay accounts using the same email addresses they used in Slack.

Because users are matched by email, invite your teammates to Relay before you import. People who cannot be matched are shown as imported users without a linked account, and you can still read their messages.

## Run the import

Only Owners and Admins can import data.

1. Click the workspace name at the top left and choose "Settings & admin".
2. In the left menu, open Data, then choose Import.
3. Click "Upload Slack export" and select the ZIP file.
4. Wait for the upload to finish. Large files take longer, and you can leave the page while it processes.
5. Review the preview of channels and users that Relay found.
6. Choose which channels to bring in and click "Start import".
7. When the import completes, Relay sends you a confirmation and the channels appear in the sidebar.

## Limits and good practice

- The export ZIP may be up to 10 GB.
- Imports respect your plan's storage allowance. Team provides 20 GB per member pooled, Business 50 GB per member and Enterprise 100 GB per member. If importing would exceed your storage you may see error RLY-FILE-507 (storage full).
- Do the import once, ideally before the team starts using Relay heavily, so history and new conversation do not interleave unexpectedly.
- Free workspaces can only see the last 90 days of message history in search, so import is most useful on a paid plan.

## After the import

Check a few channels to confirm that messages, authors and timestamps look right. Imported channels behave like any other channel: you can rename them, change who has access and set notification preferences. On Business and above, the import itself does not change your retention settings, which you can configure under Admin > Data > Retention.

## Frequently asked questions

**Can I import from Slack on the Free plan?** No. Slack import requires Team or above.

**Why are my private channels missing on Team?** Private channels and direct messages can only be imported on Business and Enterprise plans.

**Will the original timestamps change?** No, imported messages keep their original timestamps.

**Can I import more than once?** You can upload another export, but do so deliberately to avoid duplicate history.

## Related

- Invite teammates
- Manage members
- Export workspace data
- Message retention settings
