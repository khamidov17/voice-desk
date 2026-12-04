---
id: workspace-admin/manage-members
title: Invite, deactivate and manage workspace members
category: workspace-admin
updated: 2026-07-29
---
# Invite, deactivate and manage workspace members

The Members page is where Owners and Admins add people to a workspace, adjust their roles, and remove access when someone leaves. This article covers email invites, the shareable invite link, deactivation, and how those actions affect seats.

## Open the Members page

1. Click the workspace name (top left).
2. Choose "Settings & admin".
3. Select Members in the left menu.

The page lists everyone in the workspace with their role, last active date and status. Use the search box or the role filter to narrow the list.

## Invite people by email

1. On the Members page, click "Invite people".
2. Enter one or more email addresses, separated by commas.
3. Choose a role (Member or Admin; Guests are invited separately, see the guest access article).
4. Click "Send invites".

Email invites expire after 14 days. If an invite expires, open the Pending tab and choose "Resend" to issue a fresh one. New members are added to the default channels #general and #announcements automatically.

## Use the shareable invite link

Instead of emailing people one by one, you can share a link.

1. Go to Settings & admin > Members > Invite link.
2. Click "Create link".
3. Optionally restrict it to a verified email domain so that only people with an address at that domain can join.
4. Copy the link and share it.

An invite link is valid for 7 days and can be used a maximum of 100 times. After either limit is reached, create a new link. Resetting the link immediately stops the old one from working.

| Invite type | Valid for | Other limits |
|---|---|---|
| Email invite | 14 days | One recipient per invite |
| Shareable invite link | 7 days | Maximum 100 uses; can be restricted to a verified email domain |
| Guest invite | 7 days | Plan guest limits apply |

## Workspace size limits

Each plan caps the number of members: Free 15, Team 250, Business 1,000, and Enterprise unlimited. When a workspace is at its limit, new invites cannot be accepted until a seat is freed or the plan is changed. If a billing change reports error RLY-BILL-409, the seat count you chose is lower than the number of active members, so deactivate people first or choose a higher count.

## Deactivate a member

Deactivation removes someone's access without deleting what they wrote.

1. Go to Settings & admin > Members.
2. Open the member menu on the person's row.
3. Choose "Deactivate" and confirm.

The person is signed out of all devices and cannot sign in again. Their messages stay in channels, and their name remains attached to those messages. Deactivated members do not use a seat once the seat count updates, and the seat is freed at your next renewal. There is no credit for the current billing cycle. To bring someone back, open the Deactivated tab and choose "Reactivate".

## Change a role or reset two-factor

From the same member menu, Owners and Admins can choose "Change role" (see the roles and permissions article). If a member has lost their authenticator device and has no backup code, choose "Reset two-factor" so they can set it up again at their next sign-in.

## Seats and billing

Adding members mid-cycle is prorated by day. Removing members lowers the seat count at the next renewal. Guests and deactivated members do not use seats. Only Owners and Billing Admins can view the Billing pages, so an Admin who adds people may not see the cost effect.

## Plan notes

- Free: up to 15 members and 1 Owner.
- Team: up to 250 members.
- Business: up to 1,000 members, and domain-restricted invite links.
- Enterprise: unlimited members, and SCIM provisioning can create and deactivate members automatically (see the SCIM article).

## FAQ

**Why did my invite email never arrive?**
Ask the recipient to check spam for messages from notifications@mail.relayapp.com. If it is still missing, resend from the Pending tab or share the invite link.

**Is a deactivated member deleted?**
No. Their messages remain and they can be reactivated.

**Can members remove themselves?**
Members can leave a workspace from their own Preferences. Owners must transfer ownership first.

## Related

- Roles and permissions
- Guest access
- Seats and proration
- SCIM provisioning
- Audit log
