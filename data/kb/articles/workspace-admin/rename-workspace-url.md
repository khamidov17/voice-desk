---
id: workspace-admin/rename-workspace-url
title: Change your workspace name and URL
category: workspace-admin
updated: 2026-09-17
---
# Change your workspace name and URL

Every Relay workspace has a display name and a URL slug. The slug is the part of your address in front of relayapp.com, for example `acme.relayapp.com`. You can change both when your company is renamed or when you want a cleaner address. This article describes the rules for the slug, how the old address behaves, and what to do if people see a not-found error.

## Display name versus URL

The display name appears at the top left of the app, in emails and on invite pages. You can change it as often as you like. The URL slug is what people type into the browser. The slug has stricter rules because it is used for sign-in and invite links.

## Slug rules

- Length: 3 to 30 characters.
- Allowed characters: lowercase letters, numbers and hyphens.
- It must be unique across all Relay workspaces.
- You can change it once every 30 days.


## Change the workspace URL

Only Owners can change the URL.

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Overview in the left menu.
3. Under "Workspace URL", click "Change".
4. Type the new slug. Relay checks availability as you type.
5. Click "Save" and confirm the warning.

The change applies right away. Bookmarks and links that use the new slug work immediately.

## What happens to the old URL

The old URL redirects to the new one for 90 days. During this time, existing bookmarks, shared links and invite links keep working. After 90 days the old address stops redirecting, and anyone who opens it sees error RLY-WS-404, which means the workspace URL was not found. The old slug may also become available for other workspaces after the redirect period ends.

| Item | Behaviour |
|---|---|
| New URL | Active immediately |
| Old URL | Redirects for 90 days |
| After 90 days | Shows RLY-WS-404 |
| Next allowed change | 30 days after the last change |

## Things to update after a change

- Tell your team the new address and ask them to update bookmarks.
- Update the desktop and mobile apps if people are asked to enter the workspace URL at sign-in.
- Review SAML single sign-on settings. The Entity ID is built from the workspace slug in the form `urn:relay:<workspace-slug>`, so your identity provider may need the new value (see the SAML SSO setup article).
- Update any documentation or onboarding emails that include the address.

## Troubleshooting

**The new slug is rejected.** Check that it has 3 to 30 characters and uses only lowercase letters, numbers and hyphens. Names that are already taken cannot be used.

**I cannot change the URL again.** The slug can be changed once every 30 days. The page shows when you can next change it.

**People see RLY-WS-404.** They are probably using an address that no longer exists. Send them the current URL, or check the spelling of the slug.

## FAQ

**Does changing the URL affect messages or tasks?**
No. Content, members and settings are unchanged.

**Can an Admin change the URL?**
No. Only Owners can.

**Do I need to pay to change the URL?**
No. It is available on every plan.

## Related

- Create a workspace
- SAML SSO setup
- Roles and permissions
- Can't sign in
