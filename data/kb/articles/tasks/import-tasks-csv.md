---
id: tasks/import-tasks-csv
title: Import tasks from a CSV file
category: tasks
updated: 2026-07-30
---
# Import tasks from a CSV file

If you already keep a list of work in a spreadsheet, you can bring it into Relay in one step instead of creating each task by hand. The CSV import reads a comma-separated file and creates a task for every row in the project you choose. CSV import is part of the task features of every project.

## File requirements

| Requirement | Limit |
|---|---|
| Maximum rows | 5,000 rows per file |
| Maximum file size | 10 MB per file |
| Required column | Title |

If your data is larger than 5,000 rows, split it into several files and import them one after another.

## Columns

The first row of the file must contain column headers. Only Title is required.

| Column | Required? | Format |
|---|---|---|
| Title | Yes | Text |
| Assignee | No | The member's email address |
| Due date | No | YYYY-MM-DD, for example 2026-11-30 |
| Priority | No | Low, Medium, High or Urgent |
| Labels | No | One or more label names |

Assignees are matched by email, so the address must belong to a member of your workspace. Dates must be written as YYYY-MM-DD.

### Example

```
Title,Assignee,Due date,Priority,Labels
Draft launch email,ana@example.com,2026-11-30,High,marketing
Update pricing page,,2026-12-05,Medium,web
```

## Import steps

1. Prepare your spreadsheet and export it as CSV.
2. Open the project that should receive the tasks.
3. Click the "..." menu in the project header.
4. Choose "Import CSV".
5. Select your file.
6. Review the column mapping. Relay matches headers named Title, Assignee, Due date, Priority and Labels automatically.
7. Click "Import".
8. When it finishes, the new tasks appear in the project, and you get a summary of what was created.

## Tasks keys and ownership

Imported tasks get task keys like any other task, in the format `KEY-number`, continuing from the project's current numbering. Tasks without an assignee are left unassigned. Tasks without a due date have none, which also means they will not appear in Calendar view; and Timeline view only shows tasks that have both a start date and a due date.

## Plan notes

The import creates tasks inside an existing project. Free workspaces can have up to 3 task projects, so make sure you have a project available before importing. Custom fields (up to 20 per project on Business, up to 50 on Enterprise) are not part of the standard column set.

## Tips

- Do a test with a few rows first and check the result.
- Keep the Title short; use another system for long descriptions.
- Use the same label spelling throughout so labels group correctly.
- Remove blank rows at the end of the file, because each row counts toward the 5,000 limit.
- After a large import, filter by label in List view to review what was added.

## Frequently asked questions

**What is the biggest file I can import?** 10 MB, with up to 5,000 rows.

**Which column is required?** Only Title.

**How do I assign tasks during the import?** Put the member's email address in the Assignee column.

**What date format should I use?** YYYY-MM-DD.

## Related

- Create tasks
- Task views
- Recurring tasks
- Slack import
