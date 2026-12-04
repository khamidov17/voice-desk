---
id: integrations/jira-integration
title: Two-way sync between Jira and Relay tasks
category: integrations
updated: 2026-10-27
---
# Two-way sync between Jira and Relay tasks

The Jira integration keeps issues in Jira and tasks in Relay aligned. When the status or assignee changes on one side, the same change is applied to the linked item on the other side. This is useful when engineering lives in Jira but the rest of the company plans work in Relay. The Jira integration is available on Business and Enterprise plans only.

## What syncs

| Field | Direction |
|---|---|
| Status | Two-way |
| Assignee | Two-way |
| Title | Shown on the linked task |
| Other fields | Not synced |

Only status and assignee are kept in step in both directions. Fields such as labels, priority and description are not synchronized.

## Project mapping

A mapping is required. Before anything syncs you must tell Relay which Jira project corresponds to which Relay task project, and how statuses line up. For example:

| Jira status | Relay status |
|---|---|
| To Do | To do |
| In Progress | In progress |
| Done | Done |

If your Jira workflow has statuses that do not exist in Relay, map them to the closest Relay status. Unmapped statuses will not sync.

## Set up the integration

You need to be a workspace Owner or Admin, and a Jira administrator in your Atlassian account.

1. Click the workspace name and choose "Settings & admin".
2. Open Integrations in the left menu and select Jira.
3. Click "Connect" and sign in to Atlassian.
4. Approve the access request.
5. Click "Add project mapping".
6. Select the Jira project and the Relay project it should sync with.
7. Map each Jira status to a Relay status.
8. Match people. Assignees are matched by email address, so make sure members use the same email in both tools.
9. Click "Save and enable sync".

The installation is recorded in the audit log, which is kept 1 year on Business and 7 years on Enterprise.

## Linking existing items

After mapping, you can link an existing Relay task to a Jira issue from the task's side panel by pasting the Jira issue key. New tasks in a mapped project can also create a matching issue if you enable that option in the mapping.

## Plan notes and limits

- Business and Enterprise only. Team and Free workspaces cannot enable Jira sync.
- If a workspace is downgraded below Business, the Jira sync stops at the effective date of the downgrade. Existing tasks remain, but changes no longer flow between tools.
- On Free, integrations are limited to 5 in total; paid plans have no limit.

## Troubleshooting

If sync stops, check that the mapping is still valid and that the connected Atlassian account still has access to the project. Error RLY-SYNC-503 means the sync service is temporarily unavailable; wait a minute and retry, and check status.relayapp.com.

## Frequently asked questions

**Is Jira available on the Team plan?** No. It requires Business or Enterprise.

**Can I sync more than one project?** Yes, add a separate mapping for each pair.

**Which fields are synced?** Status and assignee.

## Related

- GitHub integration
- Task dependencies
- Create tasks
- Roles and permissions
