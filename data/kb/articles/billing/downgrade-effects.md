---
id: billing/downgrade-effects
title: What Happens When You Downgrade or Move to Free
category: billing
updated: 2026-09-02
---
# What Happens When You Downgrade or Move to Free

When a workspace moves to a lower plan, some features and limits change on the effective date. This article lists exactly what is affected, with the most detail on the move to the Free plan, because that is where the largest changes occur. The same effects apply whether you downgrade on purpose, cancel your subscription, or reach the end of a free trial without choosing a plan.

## When a downgrade takes effect

A downgrade, such as Business to Team, takes effect at the end of the current billing period. There is no partial refund for the time remaining. Until that date you keep all features of your current plan. To start a downgrade, go to Settings & admin > Billing > Plan and choose the lower plan.

## Business to Team

Features that exist only on Business stop working on the effective date: SAML SSO, enforced two-factor for all members, the audit log, custom message retention, custom task fields, and Jira sync. Huddles drop from 50 to 15 participants and recording is no longer available. The uptime SLA changes from 99.9% to 99.5%. Storage changes from 50 GB to 20 GB per member (pooled), and the maximum file size goes from 2 GB to 250 MB.

## Moving to Free

| Area | What happens |
|---|---|
| Message history | Messages older than 90 days become hidden (not deleted) and are kept for 60 days |
| Storage | Above 5 GB, nothing is deleted but uploads are blocked until usage is under 5 GB |
| Members | More than 15: the Owner has 14 days to choose which 15 stay active |
| Private channels | Those beyond 3 become read-only archived |
| Integrations | The oldest 5 stay; the rest are paused |
| Automations | Pause |
| Huddles | 1:1 only, 40 minutes maximum |
| Task projects | Limited to 3 |

### Message history

On Free, only the last 90 days of messages are searchable. Older messages are hidden but not deleted. They are kept for 60 days. If you upgrade again within those 60 days, the messages are restored. After 60 days they are permanently deleted.

### Storage

If your workspace uses more than 5 GB, no files are removed. However, new uploads are blocked until usage falls below 5 GB, and uploads fail with error RLY-FILE-507 (storage full). You can free space by deleting large files or upgrading.

### Members

Free supports up to 15 members. If you have more, the Owner has 14 days to choose which 15 stay active. If no choice is made, the 15 most recently active members stay active and the rest are deactivated. Deactivated members are not deleted, and their messages remain.

### Channels, integrations and automations

Private channels beyond the first 3 become read-only archived, so people can still read them. Of your integrations, the oldest 5 stay connected and the rest are paused. All automations pause, since Free has no automation runs.

## Preparing for a downgrade

1. Export anything you need. Owners and Admins can use Admin > Data > Export; the scope of an export depends on your plan.
2. Decide which 15 members will stay if you are over the Free limit.
3. Choose which 3 private channels to keep active.
4. Review installed integrations and decide which 5 matter most.
5. Check storage under Billing or Overview and delete files if you are above 5 GB.

## FAQ

**Can I undo a downgrade?**
Yes, by upgrading. Hidden messages return if you upgrade within 60 days. Members, channels and integrations can be re-enabled after the upgrade.

**Does the downgrade start immediately?**
No. It begins at the end of the current billing period.

## Related

See also: Change your plan, Cancel your subscription, Seats and proration, Refund policy, and Plans overview.
