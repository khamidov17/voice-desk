---
id: security-sso/enforce-two-factor
title: Require two-factor authentication for all members
category: security-sso
updated: 2026-11-18
---
# Require two-factor authentication for all members

Two-factor authentication (2FA) adds a second check after a password, which protects accounts even if a password leaks. Every member can turn on 2FA for themselves. On Business and Enterprise plans, an Owner or Admin can also require it for everyone in the workspace. This article explains how to enforce 2FA, what members will experience, and how to help someone who lost their device.

## Plan availability

| Plan | Members can turn on 2FA | Admins can enforce 2FA for all |
|---|---|---|
| Free | Yes | No |
| Team | Yes | No |
| Business | Yes | Yes |
| Enterprise | Yes | Yes |

## Supported methods

Relay supports an authenticator app (TOTP) and a security key (WebAuthn/FIDO2). Each person also receives 10 single-use backup codes. SMS is not supported as a second factor.

## Enforce 2FA for the workspace

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Security in the left menu.
3. Find "Two-factor authentication" and switch on "Require two-factor for all members".
4. Choose whether to give members a grace period before enforcement starts.
5. Click "Save".

Members who already use 2FA see no change. Members who do not will be asked to set it up the next time they sign in, and they cannot continue until they finish. Before enforcing, send a short note to your team so they have an authenticator app or security key ready.

## What members do

Members set up 2FA themselves:

1. Click the avatar (bottom left) and choose "Preferences".
2. Open Account security.
3. Under "Two-factor authentication", click "Set up".
4. Choose an authenticator app or a security key and follow the prompts.
5. Save the 10 backup codes in a safe place. Each works once.

The set up process is also covered in the set up two-factor article.

## Help a member who lost their device

If a member lost their phone or key, they should first use one of their backup codes to sign in and then register a new device. If they have no backup codes left, an Owner or Admin can reset 2FA for them.

1. Go to Settings & admin > Members.
2. Open the member's menu.
3. Choose "Reset two-factor".
4. Tell the member to sign in and set up 2FA again.

For personal Free accounts that do not belong to a workspace with an Admin, support can help after identity verification, with a reply within 3 business days.

## 2FA and SSO

If your workspace requires SAML SSO, authentication happens at your identity provider, so you would normally enforce multi-factor authentication there. Relay's enforced 2FA setting is useful for members who still sign in with a password, for example the Owner break-glass login described in the SAML SSO setup article.

## Monitoring

Under Security, Relay shows how many members have 2FA enabled. On Business and Enterprise, sign-ins and setting changes are also recorded in the audit log.

## FAQ

**Can I enforce 2FA on a Team workspace?**
No. Enforcement requires Business or Enterprise. Team members can still enable 2FA individually.

**Does enforcement apply to Guests?**
Yes. Everyone who signs in must use 2FA once enforcement is on.

**Will the desktop and mobile apps ask for 2FA?**
Yes. A new sign-in on any device requires the second factor.

## Related

- Set up two-factor
- Reset your password
- SAML SSO setup
- Session management
- Audit log
