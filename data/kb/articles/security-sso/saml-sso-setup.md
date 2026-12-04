---
id: security-sso/saml-sso-setup
title: Set up SAML single sign-on
category: security-sso
updated: 2026-09-09
---
# Set up SAML single sign-on

SAML single sign-on (SSO) lets your members sign in to Relay with the identity provider your company already uses. Relay works with Okta, Microsoft Entra ID, Google Workspace and OneLogin. SAML SSO is available on Business and Enterprise plans. It is not available on Free or Team.

## Before you start

- You must be an Owner or Admin of the workspace.
- Have admin access to your identity provider (IdP).
- Verify your email domain in Relay first (see below). SSO cannot be turned on for a domain that is not verified.

## Step 1: Verify your email domain

1. Click the workspace name (top left) and choose "Settings & admin".
2. Open Security in the left menu and select Single sign-on.
3. Under "Domains", click "Add domain" and enter your company domain.
4. Relay shows a DNS TXT record in the form `relay-verify=<token>`. Add it to your domain's DNS settings.
5. Return to Relay and click "Verify".

DNS changes can take up to 48 hours to propagate. If you try to continue before the record is visible, Relay shows error RLY-SSO-1007, which means the domain is not verified. Wait and try again.

## Step 2: Create the Relay app in your identity provider

Create a new SAML application in your IdP and enter these values from Relay's Single sign-on page.

| Setting in your IdP | Value |
|---|---|
| ACS URL (Single sign-on URL) | `https://auth.relayapp.com/saml/acs/<workspace-id>` |
| Entity ID (Audience) | `urn:relay:<workspace-slug>` |
| NameID | The user's email address |

Replace `<workspace-id>` and `<workspace-slug>` with the values shown on the page. The NameID must be the user's email, because Relay matches people to their accounts by email.

## Step 3: Add the IdP details to Relay

1. In your IdP, copy the IdP sign-in URL, the issuer and the signing certificate (or download the metadata XML).
2. In Relay, on Security > Single sign-on, click "Configure SAML".
3. Paste the values or upload the metadata file.
4. Click "Save".

## Step 4: Test the connection

1. Click "Test SSO". A new window opens and sends you to your IdP.
2. Sign in with a test account that exists in both systems.
3. If successful, Relay shows a green "SSO test passed" message.

## Step 5: Require SSO (optional)

After a successful test, you can switch on "Require SSO". Members must then sign in through your IdP and can no longer use a password. Owners keep a break-glass password login so that you cannot lock yourself out if your IdP has a problem. Keep your Owner credentials safe and test the break-glass login once.

SSO-managed accounts cannot change their own email address from Preferences, because the IdP is the source of that value.

## Common errors

| Code | Meaning | What to do |
|---|---|---|
| RLY-SSO-1007 | Domain not verified | Check the TXT record and wait up to 48 hours for DNS |
| RLY-SSO-1002 | SAML clock skew | Make sure your IdP and server clocks are in sync; skew above 5 minutes fails |

## Plan caveats

- SAML SSO: Business and Enterprise only.
- SCIM provisioning (automatic user creation and removal) requires Enterprise. See the SCIM article.
- If you downgrade below Business, SSO is turned off and members need passwords. Ask members to reset their passwords before the effective date.
- If you change the workspace URL, the Entity ID changes with the slug, so update your IdP.

## FAQ

**Can some members use SSO and others use passwords?**
Until you switch on "Require SSO", both methods work.

**Does SSO replace two-factor?**
Your IdP handles authentication. Relay's own two-factor enforcement is a separate setting.

## Related

- SCIM provisioning
- Enforce two-factor
- Session management
- Can't sign in
