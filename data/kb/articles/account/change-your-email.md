---
id: account/change-your-email
title: Change the Email Address on Your Account
category: account
updated: 2026-08-09
---
# Change the Email Address on Your Account

The email address on your Relay account is what you use to sign in and where we send security messages. If you have a new address, you can switch to it yourself in a few steps. This article explains the process, how long the confirmation link lasts, and when you cannot change your email on your own.

## Before you start

- You must be able to open the inbox for the new address, because Relay sends the confirmation link there.
- Your email belongs to your login, so it applies to every workspace you are in.
- If your account is managed through SAML single sign-on, you cannot change your email yourself. See "SSO-managed accounts" below.

## Change your email

1. Click your avatar in the bottom left and choose "Preferences".
2. Open the Account security tab.
3. Find the Email section and click "Change".
4. Enter your new email address.
5. Confirm your identity if asked (for example, by entering your password).
6. Click "Send confirmation link".
7. Open the email at your new address and click the link.

The confirmation link is sent to the new address, not the old one, and is valid for 24 hours. After you click it, your account switches to the new address immediately. Use the new address the next time you sign in.

The message comes from notifications@mail.relayapp.com. If it does not arrive, check your spam folder and add that sender to your safe list. If the 24 hours pass, start again from step 3 to get a fresh link.

## What changes and what does not

| Item | After you change email |
|---|---|
| Sign-in address | Switches to the new email |
| Notification emails and digests | Sent to the new email |
| Messages, tasks and files | Unchanged |
| Workspace memberships | Unchanged |
| Password and two-factor settings | Unchanged |

Receipts and invoices go to the billing contact, which is set separately under Settings & admin > Billing > Billing details for Owners and Billing Admins. Changing your personal email does not change the billing contact.

## SSO-managed accounts

If your workspace uses SAML SSO (a Business or Enterprise feature) and your account is managed by your company, you cannot change the email yourself. The email in your identity provider is used as your identity, and Relay expects it to match. Ask your company IT team or a workspace Admin to update the address in the identity provider.

## Common problems

### The link says it has expired
Confirmation links last 24 hours. Request a new one from Preferences > Account security > Email > Change.

### The new address is already in use
Each email address can belong to only one Relay login. If the address is attached to another account, remove it there first or use a different address.

### I no longer have access to my old email
You do not need the old inbox. The confirmation link goes to the new address. If you are also locked out of your password, see "Reset your password". Note that password reset links are sent to the email on file, so change the address while you can still sign in if possible.

### I cannot sign in at all
Check "Can't sign in" in the troubleshooting section. After 10 failed sign-in attempts, an account is locked for 15 minutes (error RLY-AUTH-423).

## Security tips

Relay will never ask for your password by email or chat. Only trust confirmation emails sent from notifications@mail.relayapp.com. If you receive an unexpected email-change message that you did not request, do not click the link, and report it to security@relayapp.com.

## Related

- Update your profile
- Reset your password
- Set up two-factor authentication
- Switch between workspaces
