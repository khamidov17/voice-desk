---
id: mobile/android-app
title: Using the Relay Android App
category: mobile
updated: 2026-08-18
---
# Using the Relay Android App

The Relay Android app brings channels, direct messages, huddles and tasks to your phone. This article explains the requirements, how to install and sign in, and the Android-specific settings that affect notifications and security.

## Requirements

- Android 9 or later.
- The current version of the Android app is 5.8.1. Keep automatic updates on in Google Play to stay current.
- A Relay account. One login can belong to many workspaces.

## Install and sign in

1. Open Google Play and search for "Relay".
2. Tap "Install".
3. Open the app and enter your workspace URL, such as `your-workspace.relayapp.com`, or sign in with your email.
4. Enter your password, or tap "Sign in with SSO" if your workspace uses single sign-on.
5. Enter your two-factor code if it is enabled for your account.

Mobile sessions are valid for 90 days. When a session expires you will see error RLY-AUTH-401 and be asked to sign in again. You can see and end your sessions at Preferences > Account security > Active sessions.

## Make notifications reliable

Android manages background activity aggressively to save battery, which can delay or block push notifications. To keep Relay notifications timely:

1. Open Android Settings > Apps > Relay > Battery.
2. Set battery usage to "Unrestricted".
3. Under Notifications, make sure Relay notifications are allowed.
4. In Relay, open Preferences > Notifications and confirm "Mobile push" is on.

Some phone makers add extra power-saving or "app sleeping" lists. If notifications still arrive late, remove Relay from those lists. For a complete checklist, see Push Notifications Not Working.

## App lock

You can require a fingerprint to open the app.

1. Open Preferences > Advanced > App lock.
2. Turn on "App lock".
3. Authenticate with your fingerprint to confirm.

The app locks after 1 minute in the background by default.

## Sharing files from Android

Use the paperclip icon in the message box to attach files from your gallery or file manager. You can also use the Android share sheet and choose Relay from any other app. Upload limits match your plan.

| Plan | Max file size |
|---|---|
| Free | 25 MB |
| Team | 250 MB |
| Business | 2 GB |
| Enterprise | 5 GB |

Errors RLY-FILE-413 (file too large) and RLY-FILE-507 (storage full) are explained in File Sharing Limits and Storage.

## Offline behavior

The app keeps recent messages available without a connection and queues outgoing messages. Tasks are read-only while offline. See Offline Mode on Mobile for specifics on cache size and queue time.

## Feature availability on Android

| Feature | Available on Android |
|---|---|
| Channels, DMs and threads | Yes |
| Huddles | Yes, limits depend on plan |
| Search with filters | Yes |
| Tasks | Yes, read-only offline |
| App lock | Yes (fingerprint) |
| Full admin pages | Use the web app |

## Troubleshooting

- Messages not syncing: check status.relayapp.com. If you see RLY-SYNC-503, wait a minute and try again.
- Notifications missing: set battery to Unrestricted and check Do Not Disturb.
- App crashes or looks wrong: update from Google Play, then restart the phone.
- Still stuck: sign out and back in to refresh the push token, or contact support@relayapp.com.

## Frequently asked questions

### Which Android versions are supported?
Android 9 and later. Older versions can use the web app in a supported browser.

### Does Relay work without Google Play?
The supported way to install the app is through Google Play. Other install methods are not supported.

### How do I check my app version?
Open Preferences > Advanced and look at the version shown at the bottom of the screen. The current release is 5.8.1.

## Related

- iOS App
- Offline Mode on Mobile
- Push Notifications Not Working
- Notification Settings
