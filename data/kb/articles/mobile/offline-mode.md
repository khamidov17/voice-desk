---
id: mobile/offline-mode
title: Offline Mode on Mobile
category: mobile
updated: 2026-11-18
---
# Offline Mode on Mobile

The Relay iOS and Android apps keep a local copy of your recent conversations, so you can keep reading and replying when you are on a plane, in a tunnel or in a place with weak signal. This article describes what is available offline, what is limited, and what happens when your connection returns.

## What is cached

Relay stores the following on your device so it can be used without a connection:

| Item | Offline behavior |
|---|---|
| Messages | The last 7 days, up to 500 messages per channel |
| Channel list and DMs | Available to open and read |
| Outgoing messages | Queued for up to 24 hours |
| Tasks | Read-only |
| Files | Only files you have already opened |

The cache applies to each channel separately. A very busy channel may hit the 500-message limit before 7 days have passed, in which case only the most recent 500 messages are kept. A quiet channel keeps everything from the last 7 days.

## Send messages while offline

1. Open a channel or DM that you have already loaded.
2. Type your message and send it as usual.
3. The message appears with a "waiting to send" indicator.
4. When your connection returns, Relay sends queued messages automatically in the order you wrote them.

Queued messages are held for up to 24 hours. If the device is still offline after 24 hours, the queued messages are not sent and you will see them marked as failed so you can copy the text and send it again later. Leaving the app open is not required, but make sure the app is not force-closed and that you have not signed out, because signing out clears the queue.

## Tasks while offline

Tasks are read-only offline. You can open a project and look at task titles, assignees, due dates and descriptions that were loaded earlier, but you cannot create, edit, complete or comment on tasks until you reconnect. Plan ahead if you need to update tasks: do it before you lose connection, or wait until you are back online.

## What does not work offline

- Searching for messages older than the cached 7 days.
- Starting or joining huddles.
- Uploading files. Attachments need a connection, and the upload follows your plan's per-file limit.
- Changing notification preferences or workspace settings.
- Switching to a workspace you have not opened recently.

## When you reconnect

Once the app detects a connection, it syncs in the background. New messages appear, queued messages are sent, and the cache refreshes to the latest 7 days. If you see error RLY-SYNC-503, the sync service is temporarily unavailable. Wait a minute and try again, and check status.relayapp.com for incidents.

## Offline mode and plans

Offline behavior is the same on Free, Team, Business and Enterprise. However, the history you can see is still limited by your plan: on the Free plan only the last 90 days of messages are searchable and visible, so cached content never goes beyond that window.

## Security

Cached messages are stored in the app's protected storage on your device. To add another layer of protection, turn on app lock under Preferences > Advanced > App lock, which uses Face ID, Touch ID or a fingerprint and locks after 1 minute by default. Your mobile session is valid for 90 days; if you sign out or an Admin ends your session, the local cache is removed.

## Tips

- Open the channels you care about before travelling so they are cached.
- Keep messages short while offline; the usual 10,000-character limit still applies.
- Check the queue before you close the app so nothing is left unsent.

## Frequently asked questions

### How long are my unsent messages kept?
Up to 24 hours.

### Can I read messages from last month offline?
No. Only the last 7 days, up to 500 per channel, are cached.

### Can I complete a task offline?
No. Tasks are read-only until you reconnect.

## Related

- iOS App
- Android App
- Push Notifications Not Working
- Sync Problems
