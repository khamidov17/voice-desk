---
id: account/reset-your-password
title: Reset a Forgotten Password
category: account
updated: 2026-09-04
---
# Reset a Forgotten Password

If you cannot remember your Relay password, you can reset it from the sign-in page. This article explains how to request a reset link, how long it stays valid, the password rules, and what to do if the link does not arrive or your account gets locked.

## Password requirements

Relay passwords must be at least 10 characters long. A passphrase made of several words is easier to remember and harder to guess than a short, complicated one. Use a password manager if you can, and do not reuse passwords from other sites.

## Reset your password

1. Go to your workspace sign-in page at `<slug>.relayapp.com`.
2. Click "Forgot password?".
3. Enter the email address on your account and click "Send reset link".
4. Open the email in your inbox.
5. Click the link and enter a new password of at least 10 characters.
6. Click "Save password" and sign in.

The reset link is valid for 60 minutes. It is sent from notifications@mail.relayapp.com. If 60 minutes pass before you use it, request a new link, and use the newest email because older links stop working.

## If the email does not arrive

- Check your spam or junk folder.
- Make sure you used the same address that is on your account. If you have changed email recently, try the new address.
- Wait a few minutes and try again.

Relay never asks for your password by email or chat. A real reset email only contains a link to set a new password and never asks you to reply with your current one.

## Account locked after failed sign-ins

After 10 failed sign-in attempts, your account is locked for 15 minutes. You will see error RLY-AUTH-423. Wait 15 minutes and try again, or use the reset link above. Resetting your password does not shorten the lock, so waiting is the simplest fix.

| Situation | What to do |
|---|---|
| Forgot password | Use "Forgot password?" and the 60-minute link |
| Error RLY-AUTH-423 | Wait 15 minutes, then sign in |
| Reset link expired | Request a new link |
| No reset email | Check spam, confirm the address, check safe senders |

## Single sign-on accounts

If your company uses SAML SSO (Business and Enterprise plans), you sign in through your identity provider, such as Okta or Microsoft Entra ID, and you do not have a Relay password to reset. Use your identity provider's password reset process. Workspace Owners keep a break-glass password login in case SSO is unavailable.

## Resetting two-factor authentication

Resetting your password does not turn off two-factor authentication. After you set a new password, you will still be asked for a code from your authenticator app or security key. If you lost your device, use one of your 10 backup codes. If you have none, a workspace Owner or Admin can reset two-factor for you. See "Set up two-factor authentication".

## Change your password when you know it

If you remember your current password and want to change it, open Preferences > Account security. You can also use the same page to see active sessions and sign out of other devices if you suspect someone else has used your account.

## Plan notes

Password reset works the same way on Free, Team, Business and Enterprise. Support response times differ by plan: Free replies within 3 business days and Team within 1 business day, if you need to contact support@relayapp.com.

## Related

- Can't sign in
- Set up two-factor authentication
- Change your email
- Session management
