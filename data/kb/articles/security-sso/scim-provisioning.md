---
id: security-sso/scim-provisioning
title: Automate user provisioning with SCIM
category: security-sso
updated: 2026-10-08
---
# Automate user provisioning with SCIM

SCIM (System for Cross-domain Identity Management) lets your identity provider create, update and deactivate Relay accounts automatically. When someone joins your company, they get a Relay account. When they leave, their access is removed without an admin having to act. SCIM provisioning is available on the Enterprise plan only.

## Plan availability

| Plan | SCIM provisioning |
|---|---|
| Free | No |
| Team | No |
| Business | No |
| Enterprise | Yes |

SCIM is normally used together with SAML SSO, which is available on Business and Enterprise. See the SAML SSO setup article.

## What SCIM syncs

Relay supports these attributes:

- `userName`, which is the person's email address
- `name`
- `active`, used to deactivate and reactivate accounts
- `groups`, which are mapped to channels

Changes made in your IdP (create, update and deactivate) are applied in Relay within 5 minutes.

## Set up SCIM

You need to be an Owner or Admin on an Enterprise workspace and have admin rights in your IdP.

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Security in the left menu and select Provisioning.
3. Click "Enable SCIM".
4. Click "Generate token". Copy the SCIM token and the base URL displayed on the page. The token is shown only once.
5. In your identity provider, add Relay as a provisioning application and paste the base URL and token.
6. Turn on Create Users, Update User Attributes and Deactivate Users.
7. Run a test with one user and confirm that the person appears under Settings & admin > Members.

## Token lifetime

A SCIM token is valid for 365 days. Set a reminder to generate a new token before it expires, and update it in your IdP. If the token expires, provisioning stops until you replace it, but existing accounts are not affected. Generating a new token revokes the previous one.

## How groups map to channels

You can map an IdP group to one or more Relay channels. When a person is added to the group, they are added to those channels. When removed, they are removed from them. Default channels #general and #announcements are always assigned to new members.

## What happens when a user is deactivated

When your IdP sets `active` to false, Relay deactivates the member. They are signed out, their messages stay in place, and the seat is freed at the next renewal. This is the same as deactivating from the Members page. Reactivating the user in your IdP restores their account.

## Seats and limits

Provisioned members count toward seats like any other member. Enterprise has no member cap, and the annual contract has a minimum of 100 seats. Guests and deactivated members do not use seats.

## Troubleshooting

- **Changes seem delayed.** Allow up to 5 minutes for create, update and deactivate changes to apply.
- **Authentication fails in the IdP.** Check that the token has not passed its 365-day lifetime and that you copied it completely.
- **User not appearing.** Confirm the user is assigned to the Relay app in your IdP and that their userName is a valid email.

## FAQ

**Can I use SCIM without SSO?**
Technically yes, but most organisations use both so that sign-in and provisioning follow the same source of truth.

**Are manual invites disabled?**
No. Admins can still invite people manually, although many teams choose to rely only on SCIM.

## Related

- SAML SSO setup
- Managing members
- Audit log
- Enforce two-factor
