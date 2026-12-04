---
id: tasks/task-dependencies
title: Link tasks with Blocked by and Blocking dependencies
category: tasks
updated: 2026-10-14
---
# Link tasks with Blocked by and Blocking dependencies

Some work cannot start until something else is finished. Task dependencies let you record that relationship so the right people know when they can start. Dependencies are available on Team, Business and Enterprise plans. They are not available on Free.

## The two relationships

| Relationship | Meaning |
|---|---|
| Blocked by | This task cannot proceed until another task is completed |
| Blocking | Other tasks are waiting for this task to be completed |

The two are mirror images. If task RLY-210 is "Blocked by" RLY-205, then RLY-205 shows as "Blocking" RLY-210 automatically. You only need to set one side.

## Add a dependency

1. Open the task that has to wait.
2. In the task side panel, find the Dependencies section.
3. Click "Add dependency" and choose "Blocked by".
4. Search by title or task key, for example RLY-205, and select the blocking task.
5. Click "Add".

To record it from the other direction, open the blocker, choose "Blocking" and select the waiting task. A task can have several blockers, and a blocker can hold up several tasks.

## What happens when a blocker is completed

When you complete a blocking task, Relay notifies the assignee of each task that was waiting on it. This tells people the moment they can begin, without anyone having to message them. Notifications follow each person's settings under Preferences > Notifications.

## Where dependencies show up

- On the task itself, in the Dependencies section.
- In List view, a blocked task is marked so you can tell at a glance that it is waiting.
- In Timeline view (Team and above), related tasks are easier to sequence. Remember that Timeline only shows tasks that have a start date and a due date.

## Rules and limits

- Dependencies are between tasks, typically within the same workspace. Both tasks need to be visible to the person making the link.
- You can remove a dependency at any time from the Dependencies section. Removing it does not notify anyone.
- If a blocker is archived while still open, restore or complete it before relying on the link.
- A task cannot block itself, and circular chains (A blocked by B, B blocked by A) are rejected.

## Plan notes

A Free workspace cannot create dependencies. If a workspace is downgraded to Free, the feature is no longer available from the effective date of the downgrade. Upgrading again to Team or above brings it back.

## Combine with automations

On Team and above you can create an automation rule that reacts when a task is completed, for example to move a follow-up task into "In progress". Rules count against your workspace's monthly automation runs: 1,000 on Team, 10,000 on Business and 100,000 on Enterprise. See Automations.

## Frequently asked questions

**Can I use dependencies on the Free plan?** No, they require Team or above.

**Who is notified when a blocker is done?** The assignee of each task that was blocked.

**Is "Blocking" different from "Blocked by"?** They describe the same link from opposite ends.

## Related

- Create tasks
- Task views
- Automations
- Recurring tasks
