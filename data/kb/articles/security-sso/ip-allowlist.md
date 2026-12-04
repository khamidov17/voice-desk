---
id: security-sso/ip-allowlist
title: Restrict access with an IP allowlist
category: security-sso
updated: 2026-11-05
---
# Restrict access with an IP allowlist

An IP allowlist limits sign-in to your workspace so that it only works from approved network locations, such as your office or a corporate VPN. People trying to sign in from other addresses are blocked. The IP allowlist is available on the Enterprise plan only.

## Plan availability

| Plan | IP allowlist |
|---|---|
| Free | No |
| Team | No |
| Business | No |
| Enterprise | Yes, up to 100 CIDR ranges |

## What you can add

You enter allowed addresses as CIDR ranges. A single address is written with a /32 suffix for IPv4, for example `203.0.113.7/32`, and a whole office network might be `203.0.113.0/24`. You can add up to 100 CIDR ranges per workspace.

## Set up the allowlist

You must be an Owner or Admin on an Enterprise workspace. Owners must add their own IP address first.

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Security in the left menu and select IP allowlist.
3. Click "Add range".
4. Enter a CIDR range and an optional label, such as "London office".
5. Repeat for every location you want to allow.
6. Make sure the range containing your own current IP address is in the list.
7. Switch on "Enforce allowlist" and click "Save".

Relay shows your current public IP address on the page, so you can confirm it is covered before enforcing the list. Adding your own address first prevents you from locking yourself out.

## What blocked users see

If a person tries to sign in from an address outside the list, access is refused and they see error RLY-AUTH-403, which means the IP is not allowed. The block applies to the web app, desktop and mobile apps. People working from home need either a VPN that exits through an allowed range or an admin to add their range.

| Error | Meaning | Fix |
|---|---|---|
| RLY-AUTH-403 | IP address not allowed | Connect from an allowed network or ask an Admin to add the range |

## Tips for rollout

- Collect your office and VPN egress ranges before enforcing.
- Add a label to every range so that audits are easy.
- Turn on enforcement after hours first and ask a colleague on a different network to confirm they see the expected block.
- Remember mobile users: phones on cellular networks have different addresses than office Wi-Fi.
- Review the list when your ISP or VPN provider changes your addresses.

## Recovery if you are locked out

If an Owner's own range was removed by mistake, contact support@relayapp.com from the Owner's email address. Business hours and response times depend on your support tier; Enterprise has 24/7 support, with a first response within 1 hour for severity 1 issues.

## IP allowlist and other security controls

The allowlist works together with SAML SSO, enforced two-factor and session settings. A person must pass every control that is enabled. Changes to the allowlist are written to the audit log, which Enterprise keeps for 7 years.

## FAQ

**Does the allowlist apply to Guests?**
Yes. All sign-ins to the workspace are checked.

**Does it apply to the API?**
The allowlist controls workspace sign-in. Review your API tokens separately under Preferences > Advanced > API tokens.

**How many ranges can I add?**
Up to 100 CIDR ranges.

## Related

- Session management
- SAML SSO setup
- Enforce two-factor
- Audit log
- Can't sign in
