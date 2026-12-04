---
id: account/set-up-two-factor
title: Set Up Two-Factor Authentication
category: account
updated: 2026-09-27
---
# Set Up Two-Factor Authentication

Two-factor authentication (2FA) adds a second step when you sign in, so a stolen password alone is not enough to access your account. This article explains which methods Relay supports, how to turn 2FA on, how to use backup codes, and what to do if you lose your device.

## Supported methods

Relay supports two kinds of second factor:

| Method | What you need |
|---|---|
| Authenticator app (TOTP) | An app that generates six-digit codes, on your phone or computer |
| Security key (WebAuthn/FIDO2) | A hardware security key you plug in or tap |

You can add both methods to the same account, which gives you a spare if one is unavailable.

## Turn on two-factor

1. Click your avatar in the bottom left and choose "Preferences".
2. Open the Account security tab.
3. Under "Two-factor authentication", click "Set up".
4. Choose "Authenticator app" or "Security key".
5. For an authenticator app, scan the QR code with your app and enter the six-digit code it shows. For a security key, insert or tap it when asked and give it a name.
6. Save your backup codes (see below), then click "Done".

From now on, after entering your password you will be asked for your second factor.

## Backup codes

When you enable 2FA, Relay creates 10 single-use backup codes. Each code works once, in place of your normal second factor. Download or print them and keep them somewhere safe and separate from your phone, such as a password manager. Treat them like a password.

If you use up your codes or think they may have been seen by someone else, generate a new set from Preferences > Account security > Two-factor authentication. Doing so cancels the older set.

## If you lose your device

- **You have a backup code:** Sign in with your password, choose "Use a backup code" and enter one. Then set up a new authenticator app or key.
- **You have no backup codes, workspace member:** Ask a workspace Owner or Admin to reset two-factor for you. They can do this from Settings & admin > Members. You can then set it up again.
- **Personal Free account with no Admin:** Contact support@relayapp.com with identity verification. Replies on Free plans arrive within 3 business days.

Because a person with a reset can bypass 2FA, Owners and Admins should confirm the request with the member through another channel before approving it.

## What is not supported

Relay supports authenticator apps and security keys only. Other methods are not available. If your phone is your only authenticator, we recommend also registering a security key or saving your backup codes.

## Two-factor for the whole workspace

Owners and Admins of Business and Enterprise workspaces can require two-factor for all members. Members who have not set it up are prompted at their next sign-in. This option is not available on Free or Team. See "Enforce two-factor" in the security section. Individual members on any plan, including Free and Team, can still turn 2FA on for their own account.

## Sign-in locks

Entering a wrong code counts as a failed sign-in attempt. After 10 failed attempts the account is locked for 15 minutes with error RLY-AUTH-423. Wait 15 minutes and try again with a correct code or a backup code.

## SSO users

If you sign in through your company's identity provider (SAML SSO on Business or Enterprise), your second factor is usually handled by that provider. Ask your IT team about its settings.

## Tips

- Keep your authenticator app's clock set automatically so codes stay valid.
- Register two methods when possible.
- After setup, review Preferences > Account security > Active sessions and sign out of devices you do not recognize.

## Related

- Reset your password
- Enforce two-factor
- Can't sign in
- Session management
