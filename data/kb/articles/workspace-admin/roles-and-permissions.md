---
id: workspace-admin/roles-and-permissions
title: Workspace roles and what each one can do
category: workspace-admin
updated: 2026-07-14
---
# Workspace roles and what each one can do

Every person in a Relay workspace holds exactly one role. The role decides which admin pages they can open, whether they can change settings, and whether they can see billing or delete the workspace. This article explains the five roles (Owner, Admin, Billing Admin, Member and Guest), how many Owners each plan allows, and how to change a role.

## The five roles

- **Owner**: can do everything, including managing billing, assigning ownership and deleting the workspace.
- **Admin**: manages members, channels and integrations, but cannot manage billing or change ownership.
- **Billing Admin**: sees only the billing pages. A Billing Admin cannot read channels they are not a member of and cannot change members or settings.
- **Member**: chats, joins public channels, and creates and edits tasks.
- **Guest**: sees only the channels they were invited to, and has no access to the member directory.

### Permission comparison

| Capability | Owner | Admin | Billing Admin | Member | Guest |
|---|---|---|---|---|---|
| Delete the workspace | Yes | No | No | No | No |
| See Billing pages | Yes | No | Yes | No | No |
| Change plan or payment method | Yes | No | Yes | No | No |
| Invite and deactivate members | Yes | Yes | No | No | No |
| Manage channels and integrations | Yes | Yes | No | No | No |
| Export workspace data | Yes | Yes | No | No | No |
| Create tasks and send messages | Yes | Yes | No | Yes | In invited channels only |
| See the member directory | Yes | Yes | Limited | Yes | No |

Only Owners and Billing Admins can see Settings & admin > Billing (tabs Plan, Payment method, Invoices and Billing details).

## How many Owners can a workspace have?

The number of Owners depends on the plan.

| Plan | Owners allowed |
|---|---|
| Free | 1 |
| Team | 1 |
| Business | up to 3 |
| Enterprise | up to 5 |

If you need a second person to be able to manage billing but you are on Free or Team, give them the Billing Admin role. It does not count as an Owner.

## Change someone's role

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Members in the left menu.
3. Find the person, either by scrolling or by using the search box.
4. Open the member menu on their row and choose "Change role".
5. Pick the new role and confirm.

Role changes take effect immediately and are written to the audit log on plans that include it (Business and Enterprise). Only Owners can promote someone to Owner or demote an Owner. Admins can change roles between Member and Admin only where the workspace settings allow it.

### Moving between Member and Guest

A Member can be converted to a Guest, and a Guest can be converted to a Member, from the same "Change role" menu. Converting a Guest to a Member makes them count toward your seat total and may change your bill. See the article on seats and proration for how mid-cycle additions are charged. Guests themselves do not use a seat. Guest limits per plan are covered in the guest access article.

## Messaging permissions

One workspace-level toggle affects what Admins can do with messages. Under Settings & admin > Overview > Messaging, the setting "Admins can delete any message" controls whether Admins can delete messages written by others. When it is off, only the author can delete their own message.

## Plan caveats

- All five roles exist on every plan, but the number of Owners differs as shown above.
- Guests are not available on Free. Team allows up to 10 single-channel guests, Business up to 100 guests who can each be in up to 5 channels, and Enterprise allows unlimited guests.
- Features that rely on roles, such as the audit log, enforced two-factor and SSO, are limited to Business and Enterprise.

## FAQ

**Can an Admin delete the workspace?**
No. Only an Owner can delete a workspace, from Settings & admin > Overview.

**Can a Billing Admin invite people?**
No. A Billing Admin sees only billing information. Use the Admin role for people who need to manage members.

**Who can see the audit log?**
Owners and Admins on Business and Enterprise plans, from Settings & admin > Audit log.

## Related

- Managing members: invite, deactivate and remove people
- Guest access: limits and invitations for outside collaborators
- Audit log: reviewing role changes
- Seats and proration: how adding members affects billing
