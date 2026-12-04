---
id: troubleshooting/cant-sign-in
title: Can't sign in to Relay? Fixes for the most common causes
category: troubleshooting
updated: 2026-09-14
---
# Can't sign in to Relay? Fixes for the most common causes

If you cannot get into your Relay workspace, the cause is almost always one of a handful of things: the wrong workspace URL, a wrong or forgotten password, a temporary account lock, a workspace that requires single sign-on, or a stale browser cache. This article walks through each one in the order we recommend you check them. Relay will never ask you for your password by email or chat, so if a message asks for it, do not reply.

## Quick checklist

1. Confirm the workspace URL. Your workspace lives at `<slug>.relayapp.com`. If you see error RLY-WS-404, the URL was not found, so check the spelling of the slug. If an admin recently renamed the workspace URL, the old address redirects for 90 days.
2. Check whether your workspace uses SSO. If the sign-in page shows a "Continue with SSO" button, use it instead of typing a password.
3. Reset your password if you are not sure of it (see below).
4. If you see RLY-AUTH-423, wait 15 minutes.
5. Clear cookies or the desktop cache.

## Wrong workspace URL

One Relay login can belong to many workspaces, so signing in at the wrong address is easy to do. Slugs are 3 to 30 characters long and contain only lowercase letters, numbers and hyphens. If you do not remember the slug, search your inbox for a message from notifications@mail.relayapp.com, which usually contains a link to your workspace.

## Password problems

Passwords must be at least 10 characters long. If you have forgotten yours, use "Forgot password" on the sign-in page. The reset link is sent from notifications@mail.relayapp.com and is valid for 60 minutes. If it has expired, request a new one. Check your spam folder if the email does not arrive within a few minutes.

### Account locked (RLY-AUTH-423)

After 10 failed sign-in attempts the account is locked for 15 minutes and you will see error RLY-AUTH-423. Wait the full 15 minutes before trying again, because further attempts during the lock do not help. Resetting your password does not shorten the lock, so the simplest path is to wait and then sign in carefully or use a reset link.

## SSO versus password sign-in

Workspaces on the Business and Enterprise plans can use SAML single sign-on. When SSO is required, you must sign in through your identity provider and your Relay password will not work. SSO-managed accounts also cannot change their own email address. If SSO fails, the error is usually shown on the identity provider page or as an RLY-SSO code. RLY-SSO-1002 means clock skew of more than 5 minutes between your identity provider and Relay, and RLY-SSO-1007 means the email domain has not been verified. These need an Owner or Admin to fix, so contact them.

## Session expired (RLY-AUTH-401)

Web sessions last 30 days and mobile sessions last 90 days. Business and Enterprise admins can set the web session length anywhere from 1 hour to 90 days at Security > Sessions. When a session ends you will see RLY-AUTH-401; simply sign in again.

## Blocked by an IP allowlist (RLY-AUTH-403)

Enterprise workspaces can restrict access to approved IP ranges. If you see RLY-AUTH-403, your current network is not allowed. Connect from an approved network or VPN, or ask an Owner to add your range.

## Browser and desktop fixes

| Where | What to try |
|---|---|
| Web app | Allow cookies for relayapp.com, try a private window, then hard reload with Ctrl/Cmd+Shift+R |
| Web app | Use the latest 2 versions of Chrome, Edge, Firefox or Safari |
| Desktop app | Help > Clear cache and restart |
| Mobile | Sign out and back in; update to the current version (5.8.1) |

If sign-in still fails in the desktop app, make sure you are on a supported system: Windows 10/11 or macOS 12 and later.

## Two-factor problems

If you cannot provide a code, use one of your 10 single-use backup codes. If you have none, a workspace Owner or Admin can reset two-factor for you. Personal Free accounts should contact support@relayapp.com with identity verification; Free plan replies arrive within 3 business days. Relay does not support SMS codes.

## Related

- Reset your password
- Set up two-factor authentication
- Error code reference
- Session management
- SAML SSO setup

## FAQ

**How long is the lockout?** 15 minutes after 10 failed attempts.

**How long is a reset link valid?** 60 minutes.

**Who can I contact?** support@relayapp.com. Business customers also get live chat, and Enterprise customers get 24/7 support for severity 1 issues.
