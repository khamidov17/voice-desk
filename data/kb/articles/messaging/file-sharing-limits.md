---
id: messaging/file-sharing-limits
title: File Sharing Limits and Storage
category: messaging
updated: 2026-09-09
---
# File Sharing Limits and Storage

You can share files in any channel, thread or direct message by dragging them into the message box or by clicking the paperclip icon. Every plan has a maximum size for a single file and a storage allowance for the whole workspace. This article lists those limits, explains the two upload errors you might see, and shows how to free up space.

## Limits by plan

| | Free | Team | Business | Enterprise |
|---|---|---|---|---|
| Max file size | 25 MB | 250 MB | 2 GB | 5 GB |
| Storage | 5 GB per workspace | 20 GB per member (pooled) | 50 GB per member (pooled) | 100 GB per member (pooled) |

"Pooled" means that the storage from every member is added together into one shared allowance. A Team workspace with 10 members, for example, has 200 GB in total, and any member can use as much of it as they need. On the Free plan, the 5 GB allowance is fixed for the whole workspace regardless of how many members it has.

Uploads from the iOS and Android apps follow the same per-file limits as the web and desktop apps.

## Upload and share a file

1. Open the channel or conversation where you want to share the file.
2. Drag the file into the message box, or click the paperclip icon and choose a file.
3. Add an optional message to go with it.
4. Press Enter to send.

You can attach several files at once. Each file is checked against the per-file limit separately.

## Previews

Relay shows inline previews for common formats:

- Images: PNG, JPG, GIF and WebP are previewed directly in the conversation.
- PDF: previews are available for documents up to 50 pages. Longer PDFs can still be shared and downloaded, but only the file card is shown.

Other file types appear as a file card with the name, size and a download button.

## Upload errors

### RLY-FILE-413: file too large

This error means the file is larger than your plan allows. Compare the file size with the table above. If you are on Free and your file is, say, 40 MB, the upload is rejected because the limit is 25 MB. Options are to compress the file, split it into parts, share a link to the file stored elsewhere, or move to a plan with a higher limit.

### RLY-FILE-507: storage full

This error means the workspace has used all of its storage allowance. Uploads are blocked until usage goes down or the allowance goes up. An Owner or Admin can:

1. Open the workspace name > "Settings & admin".
2. Review which large files are using space, and ask members to delete files they no longer need.
3. Upgrade the plan, or add members on a pooled-storage plan, to raise the total allowance.

Deleting a message that contains a file removes the file and frees its storage.

## After a downgrade

If a workspace moves to Free while it holds more than 5 GB, nothing is deleted. Uploads are blocked until the total is under 5 GB. Existing files remain viewable and downloadable. See Downgrade Effects for the other changes that apply on the effective date.

## Who can download files

Anyone with access to the channel can download files shared there. Guests can only download files from channels they were invited to. Huddle recordings on Business and Enterprise are a separate case: only Owners, Admins and the host can download them. See Huddles.

## Tips

- Compress large images before uploading to save storage.
- For files near your plan limit, upload from a stable connection; interrupted uploads must be started again.
- Use the search filter `has:file` to find old attachments you may want to remove. See Search Messages.

## Frequently asked questions

### Does the file size limit apply to each file or to a whole message?
It applies to each individual file. A single message can have several attachments, each within the limit.

### Do deleted files still count toward storage?
No. Once the file or the message containing it is deleted, the space is released.

### Can I increase the limit for one file?
No. The per-file limit is set by the plan. Upgrading is the only way to raise it.

## Related

- Plans Overview
- Downgrade Effects
- Huddles
- Edit and Delete Messages
