---
id: mobile/push-notifications-not-working
title: Push Notifications Not Working on Mobile
category: mobile
updated: 2026-09-30
---
# Push Notifications Not Working on Mobile

If your phone does not buzz when someone messages you, the cause is almost always a setting on the phone or in Relay rather than a problem with your workspace. Work through the checks below in order. Most people fix the issue within the first three steps.

## Quick checklist

| Check | Where | Applies to |
|---|---|---|
| "Mobile push" is on | Relay: Preferences > Notifications | iOS and Android |
| Channel set to the right level | Relay: channel > Notification preferences | iOS and Android |
| Do Not Disturb is not active | Relay: Preferences > Notifications | iOS and Android |
| Notifications allowed for Relay | Phone system settings | iOS and Android |
| Battery set to "Unrestricted" | Android Settings > Apps > Relay > Battery | Android |
| Focus modes allow Relay | iOS Settings > Focus | iOS |
| Signed out and back in | Relay | iOS and Android |

## Step 1: Check Relay notification settings

1. Click your avatar and open Preferences > Notifications.
2. Make sure "Mobile push" is switched on.
3. Check that the channel you expect notifications from is set to "All messages" or "Mentions & DMs", not "Nothing".

### Check Do Not Disturb

By default, Relay holds notifications between 22:00 and 08:00 local time. If your messages are arriving at night or very early in the morning, the schedule is likely the reason. Edit it on the same Notifications tab. See Notification Settings for details.

## Step 2: Check phone permissions

### On iPhone

1. Open iOS Settings > Notifications > Relay.
2. Turn on "Allow Notifications" and choose how alerts should appear.
3. Open Settings > Focus and check each Focus mode you use, such as Do Not Disturb, Work or Sleep. Make sure Relay is in the list of allowed apps, or that no Focus is active.

### On Android

1. Open Android Settings > Apps > Relay > Notifications and make sure notifications are allowed.
2. Open Settings > Apps > Relay > Battery and set usage to "Unrestricted". The "Optimized" and "Restricted" modes can delay or stop notifications when the app is in the background.
3. If your phone has an extra power-saving or app-sleeping feature, remove Relay from its list.

## Step 3: Refresh the push token

Your phone registers a push token with Relay when you sign in. If the token becomes outdated, notifications stop even though all settings look correct. Refresh it:

1. In Relay, open Preferences > Account security.
2. Sign out of the app.
3. Sign in again.
4. Send yourself a test message from another device or ask a teammate to mention you.

This is a safe step. It does not remove any messages or settings, and your mobile session is valid for 90 days from the new sign-in.

## Step 4: Update the app

Make sure you are on the latest release. The current version of the iOS and Android apps is 5.8.1. Update from the App Store or Google Play, restart the phone, and test again.

## Step 5: Check for service problems

If messages themselves are slow to arrive in the app, visit status.relayapp.com. Error RLY-SYNC-503 means the sync service is unavailable; retry in a minute.

## Related email notifications

If you rely on email, note that Relay sends an email digest if you have notified messages unread for 15 minutes. Official emails come from notifications@mail.relayapp.com. Check your spam folder if you expect one and cannot find it.

## When to contact support

If you have completed every step and still receive no push notifications, contact support@relayapp.com and include your phone model, operating system version and the Relay app version. Response times depend on your plan: Free replies within 3 business days, Team within 1 business day, and Business has a first response within 4 hours with live chat available Monday to Friday 08:00-20:00 UTC.

## Frequently asked questions

### Notifications work for DMs but not for a channel. Why?
That channel is probably set to "Mentions & DMs" or "Nothing". Change it to "All messages" in the channel's notification preferences.

### Notifications arrive late on Android. What should I check first?
Set the Relay battery option to "Unrestricted". Battery optimization is the most common cause of delays.

### Do I need to reinstall the app?
Usually not. Signing out and back in refreshes the push token without reinstalling.

## Related

- Notification Settings
- iOS App
- Android App
- Offline Mode on Mobile
