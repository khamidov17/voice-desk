---
id: workspace-admin/export-workspace-data
title: Export your workspace data
category: workspace-admin
updated: 2026-08-19
---
# Export your workspace data

You can download a copy of your Relay workspace data at any time. A full export is useful for backups, compliance reviews, or before you delete a workspace. This article explains who can run an export, what each plan includes, the file format, and how long it takes.

## Who can export

Only Owners and Admins can export workspace data. Members, Billing Admins and Guests do not see the export option.

## What each plan includes

| Plan | What the export contains |
|---|---|
| Free | Your own data only |
| Team | Public channels |
| Business | Public channels plus private channels |
| Enterprise | Everything, including direct messages (DMs) |

Exports include messages, task projects, file attachments and member information for the content in scope. Messages hidden on a Free workspace because they are older than 90 days are not included.

## Run an export

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Data in the left menu.
3. Click the Export tab.
4. Choose the date range and the scope available on your plan.
5. Click "Start export".

Relay emails a download link to the address of the person who started the export. The link is valid for 7 days. After that, you need to start a new export.

## File format

The export is a ZIP file. It contains the message and task data as JSON files, organised by channel and project, and all attachments in their original format in a separate folder. You can open the JSON with any text editor or load it into a database or analytics tool.

## How long it takes

Most exports finish within minutes. For workspaces over 10 GB the export takes up to 24 hours, so start it well ahead of any deadline. You can leave the page; you do not need to keep the browser open.

## Tips

- Run an export before you delete the workspace. Once the 14-day deletion window passes and data is purged, an export is no longer possible. See the delete a workspace article.
- Before a downgrade to Free, consider exporting. Messages older than 90 days become hidden after a downgrade, and are permanently deleted after 60 days if you do not upgrade again.
- Store the download in a secure location. The ZIP can contain private conversations and should be handled according to your own data policies.
- Exports are recorded in the audit log on Business and Enterprise, including who started the export and when.

## Troubleshooting

**I did not get the email.** Check spam for messages from notifications@mail.relayapp.com, and confirm the Owner or Admin who started the export has the right email on their profile.

**The link has expired.** Links last 7 days. Start a new export from Settings & admin > Data > Export.

**My private channels are missing.** Private channels are included only on Business and Enterprise. DMs are included only on Enterprise.

## FAQ

**Can I export just one channel?**
Choose the scope and date range in the export dialog to limit what is included.

**Does exporting delete anything?**
No. An export only copies data and does not change your workspace.

**Is there a limit on how many exports I can start?**
You can run more than one export, but a second export cannot start until the first finishes.

## Related

- Delete a workspace
- Message retention settings
- Audit log
- Downgrade effects
