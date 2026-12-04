---
id: integrations/github-integration
title: Connect GitHub to Relay and link pull requests to tasks
category: integrations
updated: 2026-08-04
---
# Connect GitHub to Relay and link pull requests to tasks

The GitHub integration lets your engineering team connect code changes to the work tracked in Relay. Once it is connected, any pull request that mentions a Relay task key, such as RLY-142, is linked to that task automatically, so everyone can see the status of the code without leaving the task. The GitHub integration is available on all plans, including Free.

## Before you begin

You need the following before you start:

- A Relay Owner or Admin account. Admins manage integrations; regular Members cannot install them.
- Approval from a GitHub organization owner. GitHub requires an organization owner to approve any app that requests access to an organization's repositories, so if you are not an owner you will need to ask one to approve the request.
- At least one task project in Relay. The task key prefix comes from the project key, which is 2 to 5 uppercase letters (for example RLY or WEB).

Free workspaces can have up to 5 integrations in total. The GitHub connection counts as one of them. Team, Business and Enterprise workspaces have unlimited integrations.

## Connect GitHub

1. Click the workspace name at the top left and choose "Settings & admin".
2. In the left menu, open Integrations.
3. Select GitHub, then click "Connect".
4. Sign in to GitHub when prompted and choose the organization you want to connect.
5. Choose whether Relay can see all repositories or only selected ones.
6. If you are not an organization owner, GitHub will send an approval request to an owner. The connection stays pending in Relay until the request is approved.
7. Return to Relay and confirm that the status shows "Connected".

Connection events are recorded in the audit log on Business and Enterprise plans, because integration installs are one of the logged actions.

## How task keys link pull requests

Every task has a key in the format `KEY-number`, where KEY is the project key. To link a pull request, include the key in the pull request title or description, for example "RLY-142 Fix login redirect". Relay then adds the pull request to the task's activity panel and shows its current state: open, in review, merged or closed.

A single pull request can reference several tasks, and a single task can have several pull requests. If you mention a key from a project that is not in your workspace, nothing is linked.

### What you see on the task

| Item | Where it appears |
|---|---|
| Pull request title and number | Task activity panel |
| State (open, merged, closed) | Badge next to the pull request |
| Author | GitHub username beside the entry |
| Link back to GitHub | Click the pull request title |

## Using GitHub with automations

On Team plans and above you can combine the integration with automation rules. For example, a rule can move a task to "Done" when a linked pull request is merged. Automation runs count against your monthly limit: 1,000 runs on Team, 10,000 on Business and 100,000 on Enterprise. See the Automations article for the details.

## Disconnecting GitHub

To disconnect, go to Settings & admin > Integrations > GitHub and choose "Disconnect". Existing links on tasks are kept as history, but no new pull requests will be linked. If your workspace is downgraded to Free and you have more than 5 integrations, the oldest 5 stay active and the rest are paused.

## Frequently asked questions

**Do I need a paid plan?** No. GitHub is available on every plan.

**Why does the connection say "Pending"?** GitHub is waiting for an organization owner to approve the app. Ask an owner to open the request in GitHub's organization settings.

**Can I connect more than one GitHub organization?** Each connection is made per organization, and each one counts toward the integration limit on Free.

## Related

- Create tasks (explains task keys and project keys)
- Automations
- Task dependencies
- Jira integration
