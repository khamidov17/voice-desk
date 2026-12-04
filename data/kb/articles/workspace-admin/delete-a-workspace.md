---
id: workspace-admin/delete-a-workspace
title: Delete a workspace permanently
category: workspace-admin
updated: 2026-10-21
---
# Delete a workspace permanently

If your team no longer needs a Relay workspace, an Owner can delete it. Deletion is scheduled rather than instant, so you have a window to change your mind. This article explains who can delete a workspace, what to do beforehand, the 14-day waiting period, and how long it takes for data to be fully purged.

## Who can delete a workspace

Only an Owner can delete a workspace. Admins and Billing Admins do not see the option. If you are an Owner on Business or Enterprise, make sure the other Owners agree, since any Owner can start deletion.

## Before you delete

1. **Export your data.** Once data is purged you cannot get it back. Follow the export workspace data article. Download links last 7 days.
2. **Cancel your subscription.** Deleting a workspace does not by itself stop billing on a paid plan, so cancel under Billing > Plan > "Cancel subscription" first. Enterprise customers contact their account manager. See the cancel subscription article.
3. **Tell your team.** Everyone loses access when the deletion takes effect.
4. **Check integrations.** Connected tools such as GitHub or Zapier will stop working.

## Delete the workspace

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Overview in the left menu.
3. Scroll to the bottom and click "Delete workspace".
4. Type the workspace URL to confirm.
5. Click "Schedule deletion".

## The deletion timeline

| Stage | Timing |
|---|---|
| Deletion scheduled | Day 0, the workspace remains available during the window |
| Cancel window | 14 days; cancel from the same Overview page |
| Production data purged | Within 30 days after the window ends |
| Backups purged | Within a further 35 days |

During the 14-day window you can sign in and click "Cancel deletion" on the Overview page. Cancelling restores the workspace exactly as it was. After the window ends, the workspace is removed and cancellation is no longer possible.

Backups are taken daily and kept for 35 days, which is why backup copies take an additional 35 days to be purged after production data is removed.

## What deletion removes

- All messages, tasks, files and channels
- Member and Guest access
- Integration connections and API tokens for the workspace

Individual user accounts are not deleted. People can still sign in to other workspaces they belong to. To close a personal account, see the delete your account article.

## Plan notes

- Free and Team workspaces have one Owner. If you are the only Owner you can delete directly.
- Business allows up to 3 Owners and Enterprise up to 5.
- The audit log on Business and Enterprise records who scheduled the deletion.

## Alternatives to deletion

If you only want to reduce cost, consider downgrading to Free instead. If you only want to remove old content, set a retention period (see message retention settings). If you want to stop using Relay for now but keep your data, cancel the subscription; the workspace moves to Free at the end of the paid period.

## FAQ

**Can an Admin cancel a scheduled deletion?**
Cancellation is an Owner action, as is scheduling.

**Will I be refunded?**
Refunds follow the refund policy: annual plans are refundable in full within 14 days of the first purchase or a renewal, and monthly plans are not refundable.

**Can I reuse the workspace URL?**
Once deletion completes, the slug may become available again.

## Related

- Export workspace data
- Message retention settings
- Cancel subscription
- Roles and permissions
