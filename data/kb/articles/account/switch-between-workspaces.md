---
id: account/switch-between-workspaces
title: Switch Between Multiple Workspaces
category: account
updated: 2026-11-12
---
# Switch Between Multiple Workspaces

One Relay login can belong to many workspaces. You might have a workspace for your company, one for a client project and another for a community. This article shows how to move between them quickly and how notifications and settings behave when you belong to more than one.

## Switch with the workspace rail

The workspace rail is the narrow column on the far left of the Relay window. It shows an icon for each workspace you belong to.

1. Look at the workspace rail on the left.
2. Click the icon for the workspace you want.
3. Relay loads that workspace's channels, DMs and tasks.

A small badge on an icon tells you there are unread mentions in that workspace, so you can notice activity without switching.

## Switch with the keyboard

Press Ctrl+1 through Ctrl+9 on Windows, or Cmd+1 through Cmd+9 on macOS, to jump to the workspace in that position on the rail. For example, Cmd/Ctrl+2 opens the second workspace. The shortcuts work in the web and desktop apps.

## Switch by URL

Each workspace has its own address at `<slug>.relayapp.com`. You can bookmark each one. If you open a workspace you are not signed in to, Relay asks you to sign in. If the address is mistyped or the workspace no longer exists at that slug, you will see error RLY-WS-404 (workspace URL not found). Check the spelling of the slug. If the workspace changed its URL, the old address redirects for 90 days.

## Add another workspace to the rail

- **Join an existing one:** Accept an email invite or use an invite link. Invites expire after 14 days (email) or 7 days (link). Once you accept, the workspace appears on your rail. See "Invite teammates".
- **Create a new one:** Click the plus button at the bottom of the rail and choose "Create a workspace". See "Create a workspace".

## What is shared across workspaces and what is not

| Shared across all your workspaces | Separate per workspace |
|---|---|
| Login and password | Channels, DMs and messages |
| Profile photo and display name | Members and roles |
| Two-factor settings | Plan and billing |
| Preferences (appearance and similar) | Admin settings and integrations |

You can hold different roles in different workspaces. You might be an Owner in one, a Member in another and a Guest in a third. Your plan limits depend on each workspace's own plan, so a Free workspace and a Business workspace behave differently even though you use the same login.

## Notifications across workspaces

Notification preferences are set per workspace under Preferences > Notifications, including the per-channel option of All messages, Mentions & DMs or Nothing. The default Do Not Disturb schedule is 22:00 to 08:00 local time. If a workspace is noisy, mute it by setting its channels to Mentions & DMs or Nothing without leaving.

On mobile, you can switch workspaces from the workspace picker at the top of the app. The iOS and Android apps use the same login.

## Leaving a workspace

To stop using a workspace, ask an Admin to deactivate your membership. Deactivation frees your seat at the next renewal, and your messages stay. If you own the workspace, transfer ownership first. Leaving a workspace does not delete your account. To remove the whole login, see "Delete your account".

## Sessions

Your session lasts 30 days on the web and 90 days on mobile. Business and Enterprise admins can set a custom web session length from 1 hour to 90 days. When a session ends, you will see error RLY-AUTH-401 (session expired) and need to sign in again. Each workspace may have its own session settings.

## Tips

- Order your workspace rail so the ones you use most are first, giving them the lowest shortcut numbers.
- If you use SAML SSO for a company workspace and a password for another, you may be asked to sign in separately for each.

## Related

- Welcome to Relay
- Create a workspace
- Keyboard shortcuts
- Delete your account
- Session management
