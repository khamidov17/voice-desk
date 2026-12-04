---
id: workspace-admin/audit-log
title: Review activity with the audit log
category: workspace-admin
updated: 2026-09-03
---
# Review activity with the audit log

The audit log is a chronological record of important administrative activity in your workspace. Security teams use it to investigate who changed a setting, who signed in from where, and when data left the workspace. The audit log is available on Business and Enterprise plans only.

## Plan availability and retention

| Plan | Audit log | How long entries are kept |
|---|---|---|
| Free | Not available | Not applicable |
| Team | Not available | Not applicable |
| Business | Yes | 1 year |
| Enterprise | Yes | 7 years |

Entries older than the retention period are removed automatically. If you need older records, export them to CSV regularly and store them in your own systems.

## What is logged

The audit log records the following categories of events:

- Sign-ins, including successful and failed attempts
- Role changes, such as promoting a Member to Admin
- Setting changes, such as retention, session length or SSO configuration
- Data exports, including who started them
- Integration installs and removals

Each entry shows the actor (the person who did it), the action, the target, the date and time in UTC, and the IP address where available.

## Open the audit log

1. Click the workspace name (top left) and choose "Settings & admin".
2. Select Audit log in the left menu.

Owners and Admins can open the page. Members and Billing Admins cannot.

## Filter entries

Use the filter bar at the top of the page.

1. Click "Actor" and pick one or more people.
2. Click "Date" and choose a preset or a custom range.
3. Click "Event type" to narrow to sign-ins, role changes, setting changes, exports or integration installs.
4. Click "Apply".

Filters combine, so you can ask a question like "show every role change made by this Admin during October."

## Export the audit log to CSV

1. Apply any filters you want.
2. Click "Export CSV" in the top right.
3. Relay prepares the file and downloads it to your browser.

A single CSV export can contain up to 100,000 rows. If your filter matches more than that, narrow the date range and export in several parts.

## Examples of what to look for

| Question | Filter to use |
|---|---|
| Who made someone an Admin? | Event type: Role changes |
| Did anyone export workspace data last week? | Event type: Exports, Date: last 7 days |
| Who installed an integration? | Event type: Integration installs |
| Why can't a user sign in? | Actor: that user, Event type: Sign-ins |

## Tips

- Review role changes and exports on a regular schedule, for example monthly.
- Combine the audit log with IP allowlist and enforced two-factor settings for stronger controls. Both are described in the security articles.
- Export before the retention period ends if your compliance rules require longer storage on Business.

## FAQ

**Can entries be edited or deleted?**
No. Audit log entries are read-only for everyone, including Owners.

**Does the audit log include message content?**
No. It records administrative and security events, not what people wrote in messages.

**Why do I not see Audit log in the left menu?**
You may be on Free or Team, or your role may not be Owner or Admin.

## Related

- Roles and permissions
- Export workspace data
- Enforce two-factor
- IP allowlist
- Session management
