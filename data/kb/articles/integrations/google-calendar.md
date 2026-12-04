---
id: integrations/google-calendar
title: Sync Google Calendar with Relay due dates and status
category: integrations
updated: 2026-09-12
---
# Sync Google Calendar with Relay due dates and status

The Google Calendar integration keeps your calendar and your Relay tasks in step. Task due dates show up on your calendar, and while you are in a meeting on your calendar, Relay sets your status to "In a huddle/meeting" so teammates know not to expect a quick reply. The integration is available on Team, Business and Enterprise plans. It is not available on Free.

## How it works

Calendar sync is connected per member, not per workspace. Each person who wants the sync turns it on for their own account, and only that person's tasks and calendar are involved. An Admin does not need to install anything first, but your workspace must be on a plan that includes the feature.

The integration does two things:

1. **Due date sync.** Tasks assigned to you that have a due date appear on your Google Calendar. When you change the due date in Relay, the calendar entry moves with it.
2. **Meeting status.** When your calendar shows you are in a meeting, your Relay status switches to "In a huddle/meeting" and returns to normal when the meeting ends.

## Connect your calendar

1. Click your avatar at the bottom left and choose "Preferences".
2. Open the Advanced tab.
3. Find the Calendar section and click "Connect Google Calendar".
4. Choose the Google account you want to use and grant the requested permissions.
5. Select which calendar should receive your task due dates.
6. Click "Save". The status in the Calendar section changes to "Connected".

To stop syncing, return to Preferences > Advanced > Calendar and choose "Disconnect". Entries already created on your calendar stay there until you delete them in Google Calendar.

## What syncs and what does not

| Item | Synced? |
|---|---|
| Due dates on tasks assigned to you | Yes |
| Meeting status in Relay | Yes |
| Tasks with no due date | No |
| Tasks assigned to other members | Only on their own calendars if they connect |
| Messages and huddles | No |

## Tips

- Keep your workspace time zone and your Google Calendar time zone the same, so due dates land on the day you expect.
- If you use several calendars, pick the one you actually check each day as the destination.
- Calendar sync only moves due dates. If you want to see start and end dates across projects in Relay itself, use the Calendar or Timeline view, described in the Task views article.

## Plan notes

Because the feature requires Team or above, a workspace that is downgraded to Free loses calendar sync on the effective date of the downgrade. Members can reconnect after the workspace upgrades again.

## Troubleshooting

If the Calendar section shows an error, try disconnecting and connecting again. If you see error code RLY-SYNC-503, the sync service is temporarily unavailable; wait a minute and retry, and check status.relayapp.com if it continues.

## Frequently asked questions

**Can a workspace Admin connect calendars for everyone?** No. Each member connects their own Google account from their own Preferences.

**Does it work with calendars other than Google?** This article covers Google Calendar only.

**Will teammates see the content of my meetings?** No. Relay only uses the fact that you are busy to set your status.

## Related

- Task views (Calendar and Timeline views)
- Create tasks (setting due dates)
- Recurring tasks
- Notification settings
