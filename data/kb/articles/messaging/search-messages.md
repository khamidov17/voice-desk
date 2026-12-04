---
id: messaging/search-messages
title: Search Messages, Files and Channels
category: messaging
updated: 2026-08-02
---
# Search Messages, Files and Channels

Relay offers three ways to find things: the quick switcher for jumping to a channel or person, a search inside the channel you are viewing, and a global search bar with filters for finding messages anywhere in the workspace. This article explains each one, lists the supported filters, and describes how your plan affects how far back you can search.

## Three ways to search

| Shortcut | What it does | Best for |
|---|---|---|
| Cmd/Ctrl + K | Opens the quick switcher | Jumping to a channel, DM or person by name |
| Cmd/Ctrl + F | Searches the current channel | Finding a message in the conversation you are reading |
| Global search bar (top of the window) | Searches every channel and DM you can access | Finding messages by author, date or attachment |

### Use the quick switcher

1. Press Cmd + K on macOS or Ctrl + K on Windows.
2. Start typing the name of a channel, person or recent conversation.
3. Use the arrow keys to select a result and press Enter.

The quick switcher only finds destinations, not message text. To search message content, use channel search or the global search bar.

### Search inside one channel

Press Cmd/Ctrl + F while a channel or DM is open. Type a word or phrase and Relay highlights matching messages in that conversation only. This is the fastest option when you already know where the message was posted.

## Filters in the global search bar

Click the search bar at the top of the window, type your keywords, and add filters to narrow the results. Filters can be combined in a single query.

| Filter | Example | Result |
|---|---|---|
| `from:@name` | `from:@priya` | Messages written by that person |
| `in:#channel` | `in:#launch` | Messages in that channel |
| `has:file` | `has:file` | Messages that include an attachment |
| `before:YYYY-MM-DD` | `before:2026-09-01` | Messages sent before the date |
| `after:YYYY-MM-DD` | `after:2026-08-01` | Messages sent after the date |

For example, `budget from:@priya in:#finance has:file after:2026-08-01` finds messages containing the word "budget" that Priya posted in #finance with an attachment since 1 August 2026. Dates must use the year-month-day format, including leading zeros.

### Search tips

1. Start broad, then add one filter at a time until the list is short enough to scan.
2. Combine `after:` and `before:` to define a date range.
3. Use `has:file` together with `in:#channel` to locate a document someone shared in a specific project channel.
4. Private channels and DMs only appear in your results if you are a member of them.

## How far back can you search?

Search depth depends on your plan.

| Plan | Searchable message history |
|---|---|
| Free | Last 90 days |
| Team | Unlimited |
| Business | Unlimited |
| Enterprise | Unlimited |

On the Free plan, messages older than 90 days are hidden from search and from the channel timeline. If a workspace downgrades to Free, messages older than 90 days are hidden rather than deleted and are kept for 60 days. Upgrading again within those 60 days restores them. After 60 days they are permanently deleted. See Downgrade Effects for the full list of changes.

Workspaces on Business and Enterprise can also set a custom message retention period, which limits how much history exists at all. Messages removed by retention rules no longer appear in search. See Message Retention Settings.

## What search does not show

- Messages in private channels or DMs you are not part of.
- Messages from channels you have left, unless you rejoin.
- Messages that have been deleted by their author or by an Admin.
- Archived channels that became read-only after a downgrade still appear in search for messages within your searchable range.

## Frequently asked questions

### Can I search for people who are no longer in the workspace?
Yes. Use `from:@name` with the member's handle. Their older messages remain visible and are labeled with their name unless the account was deleted, in which case messages show "Deleted user".

### Is there a limit on how many results I can see?
Results load as you scroll. There is no daily search limit on any plan.

### Why can a teammate find a message that I cannot?
Most often the message is in a private channel or DM that you are not a member of. Check your channel membership, or ask an Admin about the channel.

## Related

- Threads
- File Sharing Limits and Storage
- Keyboard Shortcuts
- Message Retention Settings
