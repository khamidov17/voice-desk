---
id: messaging/edit-and-delete-messages
title: Edit and Delete Messages
category: messaging
updated: 2026-11-11
---
# Edit and Delete Messages

Typos happen and plans change. Relay lets you edit or delete the messages you have posted, and gives workspace Admins an optional setting to remove messages written by others. This article explains who can do what, what other people see afterwards, and how deleted content is handled behind the scenes.

## Edit your own message

You can edit your own messages at any time. There is no time limit, and the option is available on every plan.

1. Hover over your message.
2. Click the three-dot menu and choose "Edit message".
3. Change the text. The message length limit is 10,000 characters.
4. Press Enter to save, or Esc to cancel.

After you save, the message shows the label "edited" next to the timestamp. Other members can see that it was changed, but Relay does not show the previous version. On mobile, press and hold your message and tap "Edit".

### Tips for editing

- Mentions you add during an edit notify the people mentioned, so be deliberate about adding or removing them.
- You can add or remove attachments while editing.
- Reactions on the message stay in place.

## Delete your own message

You can delete your own messages at any time as well.

1. Hover over your message.
2. Click the three-dot menu and choose "Delete message".
3. Confirm in the dialog.

The message disappears from the channel and from search results. If the message started a thread, the replies remain in the thread panel, and the original message shows as deleted. Files attached to a deleted message are deleted too, and the storage they used is released. See File Sharing Limits and Storage.

## Deleting other people's messages

| Role | Can delete own messages | Can delete others' messages |
|---|---|---|
| Owner | Yes | Only if the setting below is on |
| Admin | Yes | Only if the setting below is on |
| Member | Yes | No |
| Guest | Yes | No |

Admins and Owners can delete other people's messages only when "Admins can delete any message" is turned on. To change it:

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Overview.
3. Go to the Messaging section.
4. Switch "Admins can delete any message" on or off.

When the setting is off, nobody except the author can delete a message. Members and guests can never delete another person's message, regardless of the setting.

## What happens to deleted messages

When a message is deleted, it is removed from the product immediately. Backups are different: they are taken daily and kept for 35 days, so deleted messages are purged from backups within 35 days. Workspace-wide retention on Business and Enterprise plans can remove messages automatically after a period between 30 days and 7 years; see Message Retention Settings.

On the Audit log, available on Business and Enterprise, setting changes such as turning "Admins can delete any message" on or off are recorded. See Audit Log.

## Plan notes

- Edit and delete work the same way on Free, Team, Business and Enterprise.
- On Free, messages older than 90 days are hidden from the timeline, so you can only edit or delete messages within that visible window.
- Enterprise workspaces with legal hold can prevent deletion of covered messages.

## Frequently asked questions

### Can I recover a message I deleted by mistake?
No. Deletion cannot be undone from the app. If you copied the text elsewhere, you can post it again.

### Do people get notified when I edit a message?
Not unless you add a new mention. The message simply shows "edited".

### Why is the Delete option missing on someone else's message?
Either you are not an Admin or Owner, or the "Admins can delete any message" setting is off. Ask an Owner to review the setting.

## Related

- Threads
- Message Retention Settings
- Roles and Permissions
- Search Messages
