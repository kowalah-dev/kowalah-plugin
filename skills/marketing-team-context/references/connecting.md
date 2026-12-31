# Connecting Kowalah, and which organisation you landed in

Read this when the Kowalah tools are missing, fail, or return nothing.

The plugin talks to `https://mcp.kowalah.com/api/mcp` over authenticated HTTP. Every tool
is scoped to the organisations the signed-in person belongs to. There is no anonymous mode.

Nobody needs an existing Kowalah engagement. Signing in creates an account, and if nobody
from their company is here yet it creates an organisation for them too, with them as its
admin.

## Connecting

1. **Installing the plugin doesn't connect it.** In Claude, open the plugin from
   **Customize → Plugins** and go to its **Connectors** tab.
   - **Not connected:** connect it there.
   - **Not added:** add it there, then connect. On a Claude Team or Enterprise plan a
     workspace owner usually has to add it for the organisation first, under
     **Organization settings → Connectors**, with the URL `https://mcp.kowalah.com/api/mcp`.
     If they can't add it, that's who to ask.

   In Microsoft 365 Copilot Cowork, turn the Kowalah plugin on under **Customize →
   Plugins**, then sign in when the connector asks. If Kowalah isn't listed, the
   organisation restricts apps and its Microsoft 365 admin makes it available under
   **Settings → Integrated apps**. In another assistant, connect the Kowalah app or
   connector the way that assistant asks.
2. **Sign in with a work email address.** An unknown email is fine: an account is created
   and no invitation is needed. The email domain decides where they land, so a personal
   address (gmail, outlook) never reaches their company's organisation.
3. Approve the connection.

## Which organisation they landed in

Every Kowalah account belongs to an organisation. On sign-up the person lands in one of
two:

- **Their company's organisation**, if its email domain is already registered. They join
  it, usually as a `member`.
- **A new organisation of their own**, if it isn't. They are its only admin, and it holds
  nothing yet.

Call `kowalah_get_update` with no query. A working connection returns `kind: "home"` with
their `organizations` (each with `id`, `name` and `role`).

- **More than one organisation:** several tools need `organization_id`. Ask which one;
  never guess.
- **Check by shape, never by name.** A new organisation is named from the email domain, so
  it can look exactly like the company's real one. It is new and empty when all of these
  hold: one organisation, `role` is `admin`, `kowalah_get_operating_model` returns one unit
  and no processes, and `kowalah_get_update` shows no projects or deliverables.

## What to do about it

- **A new organisation, and that's what they expected.** Fine. They are the admin and can
  set everything up. Carry on with the team setup.
- **They expected their company's organisation.** Say so before they set anything up:
  anything saved now goes where nobody else can see it. Their Kowalah contact or their
  organisation's admin attaches the account to the right organisation.
- **Their company's organisation.** The normal case. If their team has no layer yet, they
  are the first to set it up.

## If something fails

If it isn't one of these, look it up. With the connector working, search Kowalah's docs with
`kowalah_search_docs`, using a few keywords and nothing about the user or their company.
Without it, or if that tool isn't there, use
https://docs.kowalah.com/get-started/troubleshooting: read it if you can open web pages,
otherwise give them the link.

- **No Kowalah tools at all, or every call fails:** the connector isn't connected. The
  skills load either way, so this is easy to miss. Walk them through Connecting.
- **401 or an authentication error:** the session expired. Sign in again.
- **`User not found for Clerk user: …`** or **`… has no active organization
  memberships`:** sign-in worked but the account wasn't set up properly. Not their fault;
  their Kowalah contact fixes it.
- **`kind: "no_organisation"` from `kowalah_get_context`:** they are signed in but belong
  to no organisation. Kowalah keeps nothing for them until they finish setting one up at
  https://app.kowalah.com or accept an invitation. Use the local file meanwhile.
