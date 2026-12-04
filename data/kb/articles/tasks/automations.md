---
id: tasks/automations
title: Build task automation rules
category: tasks
updated: 2026-11-11
---
# Build task automation rules

Automations take care of repetitive task updates for you. A rule watches for something to happen, checks that your condition is true, and then performs an action. Automations are available on Team, Business and Enterprise plans. Free workspaces have no automation runs.

## Anatomy of a rule

Every rule has three parts:

| Part | What it does | Example |
|---|---|---|
| Trigger | The event that starts the rule | A task is completed |
| Condition | An optional check that must pass | Priority is Urgent |
| Action | What Relay does when the rule fires | Post a message in #ops |

## Create a rule

1. Open the project you want to automate.
2. Click "Automations".
3. Click "New rule".
4. Choose a trigger.
5. Add a condition if you want the rule to apply only to certain tasks, for example a specific label or assignee.
6. Choose an action.
7. Name the rule and click "Turn on".

Rules apply to the project they are created in. You can pause a rule from the Automations page at any time and turn it back on later.

## Run limits

Each execution of a rule is one automation run. Runs are counted per workspace per month.

| Plan | Automation runs per month |
|---|---|
| Free | None |
| Team | 1,000 |
| Business | 10,000 |
| Enterprise | 100,000 |

The Owner is emailed when usage reaches 80% of the monthly limit. Rules that exceed the limit pause until the limit resets, so a busy workspace should watch usage. Rules do not run if their condition is not met, but you should still write conditions narrowly so that rules do not fire more than necessary.

## Downgrades

If a workspace is downgraded to Free, automations pause. They do not get deleted, so they can be resumed after upgrading to a plan that includes them.

## Ideas for rules

- When a task is marked Urgent, notify a channel.
- When a task is completed, post a message with its key and title.
- When a linked pull request is merged, move the task to Done (requires the GitHub integration; include the task key in the pull request title).
- When a task is assigned to a particular person, add a label.

## Tips

- Start with one rule and watch the run count for a few days before adding more.
- Use clear names, such as "Notify #ops on Urgent", so teammates understand what each rule does.
- Combine rules with dependencies: when a blocker is completed, start the follow-up work.
- Reserve Zapier for flows that reach other apps; use Relay automations when everything happens inside Relay.

## Permissions

Members with access to a project can see its rules. Admins and Owners can manage rules across projects. Changes to workspace integrations used by a rule appear in the audit log on Business and Enterprise plans.

## Frequently asked questions

**Does a rule that does not fire use a run?** No, a run is counted when the rule executes.

**What happens at the limit?** Rules pause until the next month and the Owner is emailed at 80% usage.

**Are automations on Free?** No, the Free plan has no automation runs.

## Related

- Create tasks
- Task dependencies
- Recurring tasks
- GitHub integration
- Zapier
