---
id: getting-started/create-a-workspace
title: Create a New Workspace
category: getting-started
updated: 2026-07-19
---
# Create a New Workspace

A workspace is the shared home for your team's channels, messages, tasks and files. This article explains how to create one, how to choose a workspace URL, and what you get during the free trial.

## Before you start

You need a Relay login, which is tied to your email address. If you do not have one yet, you create it as part of the steps below. Whoever creates a workspace becomes its Owner, the role that can do everything in the workspace, including managing billing and deleting the workspace.

You can create as many workspaces as you like with a single login. Each one has its own members, channels and billing.

## Create the workspace

1. Go to relayapp.com and choose "Create a workspace", or, if you are already signed in, open the workspace rail on the left and click the plus button.
2. Enter your email address and confirm it using the link we send you.
3. Type a workspace name, such as the name of your company or team.
4. Choose a workspace URL (the slug). Your workspace will be available at `<slug>.relayapp.com`.
5. Optionally invite teammates by email. You can skip this and do it later.
6. Click "Create workspace".

Relay creates the workspace with two default channels, #general and #announcements, and drops you into #general.

## Choosing the workspace URL

The slug has some simple rules:

| Rule | Detail |
|---|---|
| Length | 3 to 30 characters |
| Allowed characters | Lowercase letters, numbers and hyphens |
| Uniqueness | Each slug can only belong to one workspace |

The URL can be changed later, but only once every 30 days. After a change, the old URL redirects to the new one for 90 days. Because people bookmark and share workspace links, pick a name you are happy to keep. If someone opens a URL that does not exist, they see error RLY-WS-404 (workspace URL not found), which is usually a typo in the slug.

## The 14-day Business trial

Every new workspace gets a 14-day free trial of the Business plan. No credit card is needed. During the trial you can try features such as huddles with up to 50 people, SAML SSO and the audit log.

When the 14 days end, the workspace moves to the Free plan unless you choose a paid plan first. The Free plan allows up to 15 members, 5 GB of storage per workspace, up to 3 private channels, up to 3 task projects and 90 days of searchable message history. See "Plans overview" to compare plans before the trial ends.

## After you create the workspace

A good order for setting up is:

1. Add your profile photo and status under Preferences > Profile.
2. Invite your first teammates. See "Invite teammates".
3. Create channels for your main topics. See "Channels and DMs".
4. Open "Settings & admin" from the workspace name to review roles and security.

## Plan caveats

- Free workspaces have exactly 1 Owner. Team workspaces also have 1 Owner, Business workspaces allow up to 3, and Enterprise workspaces allow up to 5.
- Free workspaces are limited to 15 members. If you invite more people, you will need to upgrade.

## FAQ

### Can I rename the workspace later?
You can change the display name at any time from Settings & admin > Overview. The URL slug has its own 30-day limit, described above.

### Can I create a workspace with a company email address?
Yes. Any email address you can confirm works. If your company later turns on SAML SSO (Business and Enterprise), members sign in through your identity provider instead.

### I created a workspace by mistake. How do I remove it?
An Owner can delete a workspace from Settings & admin > Overview. See "Delete a workspace" for the 14-day scheduling window.

## Related

- Welcome to Relay
- Invite teammates
- Plans overview
- Switch between workspaces
