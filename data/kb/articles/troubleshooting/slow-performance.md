---
id: troubleshooting/slow-performance
title: Why is Relay running slowly?
category: troubleshooting
updated: 2026-11-05
---
# Why is Relay running slowly?

If Relay feels sluggish, with channels that take a long time to open, typing that lags, or video that stutters, a few common factors are usually responsible. This article lists them from the quickest to check to the least common, and explains what you can do on your own before contacting support.

## Quick wins

1. Close huddles you are not using. A huddle left open in the background keeps audio and video running and uses CPU and bandwidth. Click the headphones icon to leave.
2. Update the desktop app. The current desktop version is 6.2.1 for Windows 10/11 and macOS 12 and later. Mobile apps should be on 5.8.1.
3. Hard reload the web app with Ctrl/Cmd+Shift+R.
4. Use Help > Clear cache and restart in the desktop app.
5. Make sure your browser is one of the latest 2 versions of Chrome, Edge, Firefox or Safari.

## Browser extensions

Heavy browser extensions, such as ad blockers with large filter lists, page rewriters and tools that scan every page, can slow the web app. Open Relay in a private window with extensions disabled. If it is faster, re-enable extensions one at a time to find the culprit. You can also switch to the desktop app, which is not affected by browser extensions.

## Large workspaces

Workspaces with more than 10,000 channels load more slowly, especially at start-up, because the client has to build a longer channel list. If your workspace is in that range, admins can help by archiving unused channels and encouraging members to leave channels they no longer need. Members can also mute channels and hide those they do not follow.

## Huddle quality

| Plan | Huddle capacity |
|---|---|
| Free | 1:1 only, 40 minutes max |
| Team | Up to 15 people, screen share |
| Business | Up to 50 people, recording |
| Enterprise | Up to 100 people, recording |

Larger huddles and screen sharing need more bandwidth. If video is choppy, turn off your camera, close other bandwidth-heavy apps, or move closer to your Wi-Fi router. Captions are available on Business and above.

## Slow uploads

Upload time depends on file size and your connection. Each plan has a maximum file size: 25 MB on Free, 250 MB on Team, 2 GB on Business and 5 GB on Enterprise. Errors RLY-FILE-413 (too large) and RLY-FILE-507 (storage full) mean the upload was rejected rather than slow. Image previews work for PNG, JPG, GIF and WebP, and PDF previews cover up to 50 pages.

## Slow search

Search is fastest when you narrow it with operators: `from:@name`, `in:#channel`, `has:file`, `before:YYYY-MM-DD` and `after:YYYY-MM-DD`. Free workspaces search only the last 90 days of messages, while paid plans search unlimited history. Use Cmd/Ctrl+K for the quick switcher to jump to a channel instead of scrolling.

## Is it just me?

Check status.relayapp.com. If there is an incident, performance should recover once it is resolved. Errors such as RLY-SYNC-503 indicate the sync service is unavailable; wait a minute and retry. Otherwise, try a different network, since corporate proxies and VPNs sometimes add delay.

## Information to send to support

If nothing helps, email support@relayapp.com with:

- your client (web, desktop, iOS or Android) and version
- the browser and operating system
- roughly how many channels you belong to
- when the slowness occurs and whether it affects all workspaces

Business customers can use live chat, Monday to Friday 08:00-20:00 UTC, with a first response within 4 hours.

## Related

- Sync problems
- Error code reference
- Huddles
- File sharing limits
- Search messages

## FAQ

**Will clearing the cache delete my messages?** No. Messages are stored on the server and reload after the cache is cleared.

**Does a higher plan make Relay faster?** Plans change limits and uptime commitments (99.5% Team, 99.9% Business, 99.99% Enterprise), not everyday speed.
