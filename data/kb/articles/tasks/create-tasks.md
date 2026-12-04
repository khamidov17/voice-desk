---
id: tasks/create-tasks
title: Create and organize tasks in Relay
category: tasks
updated: 2026-07-09
---
# Create and organize tasks in Relay

Tasks are how work gets tracked in Relay alongside your conversations. A task belongs to a project, has an owner and a due date, and moves through statuses until it is done. This article explains how to create tasks, what each field does and how subtasks and task keys work.

## Create a task

There are two quick ways to start a task:

1. Press `T` anywhere in Relay to open the new task dialog.
2. Open a project and click "+ New task".

Then fill in the fields and save:

1. Enter a title. This is the only information you must supply.
2. Choose an assignee from the workspace members.
3. Pick a due date.
4. Set a priority.
5. Add labels to group related work.
6. Write a description with any context or links.
7. Click "Create".

## Task fields

| Field | Details |
|---|---|
| Title | Required. Short description of the work |
| Assignee | One workspace member |
| Due date | Calendar date the task is due |
| Priority | Low, Medium, High or Urgent |
| Labels | Free-form tags to filter and group tasks |
| Description | Longer notes, checklists and links |

On Business and Enterprise plans, projects can also have custom fields: up to 20 per project on Business and up to 50 per project on Enterprise. Free and Team plans do not include custom fields.

## Subtasks

You can break a task into smaller pieces with subtasks. Subtasks nest 2 levels, meaning a task can have subtasks, and those subtasks can have their own subtasks, but no deeper. To add one, open the parent task and click "Add subtask".

## Task keys

Every task gets a key in the format `KEY-number`, for example RLY-142. The KEY part is the project key, which is 2 to 5 uppercase letters chosen when the project is created. The number increases for each new task in that project. Use the key to refer to a task in messages and in pull request titles when the GitHub integration is connected.

## Project limits by plan

| Plan | Task projects |
|---|---|
| Free | Up to 3 |
| Team | Unlimited |
| Business | Unlimited |
| Enterprise | Unlimited |

If your Free workspace already has 3 projects, you need to upgrade or archive existing work before adding a new project.

## Completing and archiving

Mark a task done by changing its status or ticking its checkbox. Done tasks can be archived to keep a project tidy. Archived tasks remain searchable and can be restored at any time from the archive.

## Tips

- Use priority consistently. Reserve Urgent for work that cannot wait.
- Keep titles short and put detail in the description.
- Use labels for categories that cut across assignees, such as "bug" or "design".
- If you create many tasks at once, consider importing them from a spreadsheet; see Import tasks from a CSV file.

## Frequently asked questions

**Can I assign a task to several people?** A task has one assignee. Use subtasks to split work between people.

**Who can create tasks?** Members create tasks. Guests only see the channels they have been invited to.

**Can I change a task key?** The key is generated from the project key and a running number.

## Related

- Task views
- Recurring tasks
- Task dependencies
- Automations
- Import tasks from a CSV file
