---
id: security-sso/session-management
title: Manage sessions and sign out of devices
category: security-sso
updated: 2026-10-27
---
# Manage sessions and sign out of devices

A session is the period during which a device stays signed in to Relay without asking for your credentials again. This article covers how long sessions last, how members can sign out of other devices, how admins can change the session length, and what the "session expired" error means.

## Default session lengths

| Client | Session length |
|---|---|
| Web app | 30 days |
| Mobile apps (iOS and Android) | 90 days |

When a session ends, you are asked to sign in again. If you see error RLY-AUTH-401, your session has expired. Sign in again to continue; no data is lost.

## For members: sign out of other devices

If you lost a phone, used a shared computer, or simply want to tidy up, you can end sessions remotely.

1. Click your avatar (bottom left) and choose "Preferences".
2. Open the Account security tab.
3. Scroll to "Active sessions". Each row shows the device, browser or app, approximate location and last activity.
4. Click "Sign out" next to a single device, or "Sign out of all other devices".

Signing out removes access on that device immediately. If you suspect someone else had access, also reset your password and review your two-factor settings (see the reset your password and set up two-factor articles).

## For admins: change the web session length

Owners and Admins on Business and Enterprise plans can set how long web sessions last.

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Security in the left menu and select Sessions.
3. Choose a session length between 1 hour and 90 days.
4. Click "Save".

A shorter session is safer for shared or sensitive environments but means people sign in more often. A longer session suits teams that want fewer interruptions. The setting applies to web sessions only. Mobile sessions follow the 90-day default.

| Plan | Can customise session length |
|---|---|
| Free | No (30 days) |
| Team | No (30 days) |
| Business | Yes, 1 hour to 90 days |
| Enterprise | Yes, 1 hour to 90 days |

## For admins: force sign-out of all members

If you suspect a security problem, such as a leaked credential, you can end every active session in the workspace.

1. Go to Settings & admin > Security > Sessions.
2. Click "Sign out all members".
3. Confirm the action.

All members, including you, are signed out and must sign in again. If SSO is required, they sign in through your identity provider. The action is recorded in the audit log on Business and Enterprise.

## Sessions and SSO

When you use SAML SSO, Relay sessions still follow the lengths above, but signing in again also checks your identity provider. If a person is deactivated in your IdP and you use SCIM provisioning on Enterprise, their access is removed within 5 minutes.

## Tips

- Encourage members to review "Active sessions" every few months.
- Use app lock on mobile (Preferences > Advanced > App lock) as an additional layer on phones.
- Combine shorter sessions with enforced two-factor for sensitive workspaces.

## FAQ

**Why was I signed out early?**
An admin may have set a shorter web session or forced a sign-out for everyone.

**Does signing out of other devices delete my data?**
No. Messages and tasks are stored in the workspace.

**Can members set their own session length?**
No. Only admins on Business and Enterprise can change the web session length.

## Related

- Enforce two-factor
- SAML SSO setup
- IP allowlist
- Can't sign in
