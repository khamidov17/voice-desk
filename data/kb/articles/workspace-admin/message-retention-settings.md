---
id: workspace-admin/message-retention-settings
title: Configure message retention
category: workspace-admin
updated: 2026-10-02
---
# Configure message retention

Message retention controls how long Relay keeps the messages in your workspace. By default, paid workspaces keep messages forever. Business and Enterprise administrators can set a shorter period so that older messages are removed automatically. This article explains the options, where to find them, and how deleted messages are purged from backups.

## Default behaviour by plan

| Plan | Message history | Retention controls |
|---|---|---|
| Free | Searchable for the last 90 days | None |
| Team | Unlimited, kept forever | None |
| Business | Unlimited by default | Workspace-wide retention, 30 days to 7 years |
| Enterprise | Unlimited by default | Workspace-wide retention plus per-channel rules and legal hold |

On Free, messages older than 90 days are hidden. That is a plan limit, not a retention setting, and it is explained in the downgrade effects article.

## Set workspace-wide retention

You need to be an Owner or Admin on a Business or Enterprise workspace.

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Data in the left menu.
3. Click the Retention tab.
4. Choose "Keep messages for a limited time".
5. Select a period from 30 days to 7 years, or enter a custom number of days.
6. Review the warning that shows how many messages will be affected, then click "Save".

Once saved, messages older than the chosen period are deleted permanently. Deletion applies to all channels and direct messages in the workspace. Take an export first if you may need the content later (see the export workspace data article).

## Enterprise: per-channel rules and legal hold

Enterprise workspaces get two extra controls on the same Retention tab.

- **Per-channel rules**: set a different retention period for a specific channel, which overrides the workspace-wide period.
- **Legal hold**: freezes deletion for selected channels or people so that content is preserved while a legal matter is open. A hold overrides any retention period until it is released.

## What happens to deleted messages

When a message is removed by a retention rule, or deleted by a person, it disappears from the app immediately. Backups are taken daily and kept for 35 days, so deleted messages are purged from backups within 35 days. After that window, the content cannot be recovered.

| Step | Timing |
|---|---|
| Message leaves the app | Immediately when deleted or when retention applies |
| Purged from backups | Within 35 days |

## Changing or removing a retention period

If you lengthen the retention period, messages that are still within the new period are kept. Messages that were already deleted under the previous shorter rule cannot be restored. If you switch back to "Keep forever", only messages created from that point and those not yet deleted are retained.

## Plan caveats

- Custom retention is not available on Free or Team.
- If you downgrade from Business to Team, your retention setting is removed and the workspace goes back to keeping messages forever.
- Retention changes are recorded in the audit log (Business and Enterprise).

## FAQ

**Does retention apply to files?**
Attachments are removed together with the message that contains them.

**Can members opt out of retention?**
No. The rule applies to the whole workspace.

**What is the shortest period I can set?**
30 days. The longest is 7 years.

## Related

- Export workspace data
- Delete a workspace
- Audit log
- Downgrade effects
