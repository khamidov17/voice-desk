---
id: troubleshooting/sync-problems
title: Fixing messages and tasks that won't sync
category: troubleshooting
updated: 2026-08-19
---
# Fixing messages and tasks that won't sync

Relay keeps your messages, tasks and read state in step across the web app, the desktop app and the iOS and Android apps. When something looks out of date, such as a message you sent not appearing on your phone or a task status that differs between devices, the cause is usually a short service interruption, a poor connection or a stale client. This article explains how to diagnose and fix sync problems.

## What RLY-SYNC-503 means

If you see error RLY-SYNC-503, the sync service is temporarily unavailable. This is not something wrong with your account. The recommended response is:

1. Wait one minute and retry.
2. Open status.relayapp.com to see whether there is an active incident.
3. If the status page shows all systems operational and the error persists, continue with the steps below.

## Step-by-step fixes

### Web app

1. Check your internet connection and try loading another site.
2. Hard reload the page with Ctrl+Shift+R (Windows) or Cmd+Shift+R (Mac).
3. Confirm you are on one of the latest 2 versions of Chrome, Edge, Firefox or Safari.
4. Try a private window to rule out extensions or cookies.

### Desktop app

1. Make sure you are on the current version, 6.2.1.
2. Choose Help > Clear cache and restart.
3. If the problem remains, quit the app fully and open it again.

### iOS and Android

1. Update to the current version, 5.8.1.
2. Pull down in the channel list to refresh.
3. Sign out and sign back in, which also refreshes your push token.
4. Check that the phone has a working data or Wi-Fi connection.

## Mobile offline behavior

The mobile apps keep a local cache so you can read while offline. The last 7 days of messages, up to 500 per channel, are cached. Messages you write while offline are queued for up to 24 hours and are sent when the connection returns. Tasks are read-only offline, so edits to tasks wait until you are back online. If you are offline for longer than 24 hours, queued messages may not be delivered, so copy anything important before reconnecting.

| Item | Offline behavior |
|---|---|
| Message history | Last 7 days, up to 500 per channel |
| Outgoing messages | Queued for up to 24 hours |
| Tasks | Read-only |

## Sync problems with integrations

Integration data can lag behind Relay for different reasons than client sync. Google Calendar sync is connected per member at Preferences > Advanced > Calendar and is available on Team and above. Jira two-way sync (Business and above) requires a project mapping. If an integration stops updating, disconnect and reconnect it from Settings & admin > Integrations. Workspaces on the Free plan can use up to 5 integrations; any beyond the oldest 5 are paused after a downgrade, which can look like a sync failure.

## Plan notes

Sync behavior is the same on every plan, but the uptime commitment differs: Team 99.5%, Business 99.9% and Enterprise 99.99%. Support response times also vary. Free replies within 3 business days, Team within 1 business day, and Business gets a first response within 4 hours with live chat. Enterprise has 24/7 support with a 1-hour first response for severity 1 issues.

## When to contact support

Email support@relayapp.com and include:

- the exact error code, such as RLY-SYNC-503
- which client and version you are using
- the time the problem started, with your time zone
- whether it affects one device or all of them

## Related

- Error code reference
- Slow performance
- Offline mode
- Push notifications not working
- Can't sign in

## FAQ

**Is my data lost when sync fails?** No. Messages are stored on the server, and queued mobile messages are sent when you reconnect within 24 hours.

**How often should I check the status page?** Whenever you see RLY-SYNC-503 or several people report problems at once.
