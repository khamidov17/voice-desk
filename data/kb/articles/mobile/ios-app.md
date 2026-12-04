---
id: mobile/ios-app
title: Using the Relay iOS App
category: mobile
updated: 2026-07-22
---
# Using the Relay iOS App

The Relay iOS app gives you channels, direct messages, huddles and tasks on your iPhone. This article covers requirements, installation, signing in, app lock and the settings you are most likely to need.

## Requirements

- iOS 16 or later.
- The current version of the iOS app is 5.8.1. Update from the App Store to get the latest fixes.
- A Relay account. One login can belong to many workspaces.

Relay does not offer a wearable app, so notifications on a paired watch simply mirror what your iPhone shows according to your system settings.

## Install and sign in

1. Open the App Store and search for "Relay".
2. Tap "Get" to install.
3. Open the app and enter your workspace URL, which looks like `your-workspace.relayapp.com`, or sign in with your email.
4. Enter your password, or choose "Sign in with SSO" if your workspace uses single sign-on.
5. If two-factor is enabled, enter the code from your authenticator app or use a security key.

Mobile sessions last 90 days. After that, or if an Admin signs you out, you will see error RLY-AUTH-401 (session expired) and need to sign in again.

## Switch workspaces

Tap the workspace icon on the left rail, or tap your workspace name at the top of the screen, and pick another workspace. All the workspaces you belong to are listed.

## Notifications on iPhone

For push notifications to work you need to allow them at two levels:

1. In iOS Settings > Notifications > Relay, allow notifications.
2. In Relay, open Preferences > Notifications and make sure "Mobile push" is on.

If you use Focus modes, such as Do Not Disturb or Work, make sure Relay is allowed in the Focus you have active. See Push Notifications Not Working for a full checklist and Notification Settings for per-channel options.

## App lock

Protect the app with Face ID or Touch ID:

1. Open Preferences > Advanced > App lock.
2. Turn on "App lock".
3. Choose Face ID or Touch ID, depending on your device.

By default, the app locks after 1 minute in the background. You can pick a different delay on the same screen.

## Sending files from your phone

You can attach photos, videos and documents from the message box. Uploads from the iPhone follow the same limits as other clients: 25 MB per file on Free, 250 MB on Team, 2 GB on Business and 5 GB on Enterprise. If you see RLY-FILE-413 the file is too large for your plan, and RLY-FILE-507 means workspace storage is full. See File Sharing Limits and Storage.

## Working offline

The app caches recent messages so you can read them without a connection, and queues messages you send while offline. Tasks are read-only offline. Details are in Offline Mode on Mobile.

## Feature availability on iOS

| Feature | Available on iOS |
|---|---|
| Channels, DMs and threads | Yes |
| Huddles (voice and video) | Yes, limits depend on plan |
| Search | Yes, same history depth as your plan |
| Tasks | Yes, read-only when offline |
| App lock | Yes |
| Admin settings | Use the web app for full admin pages |

## Troubleshooting

- App will not open or sign in: update to the latest version, then sign out and back in.
- Messages are not loading: check your connection and the status page at status.relayapp.com. Error RLY-SYNC-503 means the sync service is unavailable; retry in a minute.
- No notifications: follow the steps in Push Notifications Not Working.

## Frequently asked questions

### Does the iPhone app work on older iOS versions?
The app requires iOS 16 or later. Devices that cannot run iOS 16 can use the web app in Safari instead.

### Is there an iPad version?
This article covers iPhone usage. For other devices, the web app works in a supported browser.

### Can I be signed in to several workspaces at once?
Yes. You stay signed in to every workspace on your login and can switch from the workspace rail.

## Related

- Android App
- Offline Mode on Mobile
- Push Notifications Not Working
- Notification Settings
