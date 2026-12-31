# Kowalah plugin for Claude

Whatever's top of your list, we'll help you land it.

For marketing team leaders and their teams. Tell it the project you're working on: a
campaign, an event, leads going cold, next year's plan. You get a first draft that passes,
built from what good teams do (the steps, KPIs and benchmarks with their source), your
team's context and your real numbers from the tools you've connected. With Kowalah, the
team keeps what worked: its context, its goals and results, and how it does the work, so
whoever comes next starts from there.

Kowalah is a UK Anthropic implementation specialist: we help organisations roll out Claude
and get measurable value from it.

The skills work without an account. Connecting Kowalah is what lets the team keep and share
what it sets up.

> **Sign up with your work email address.** Signing in creates an account if you don't have
> one — no invitation needed — and places you in an organisation, because every Kowalah
> account belongs to one. If your company's domain is registered with Kowalah, that's your
> company's organisation and everything works. If it isn't, you get a brand-new empty
> organisation of your own instead, and every tool will return valid but empty results
> until someone attaches you to the right one. See [kowalah.com](https://kowalah.com).

## Install

Kowalah is in Anthropic's plugin directory. How you get it depends on your Claude plan.

### Claude Team or Enterprise

Your Claude workspace owner decides which plugins and connectors your organisation can
use, so they set Kowalah up first. Until they do, Kowalah won't appear in your
**Discover** tab, and you can't add its connector yourself.

**The owner, once, in Organization settings:**

1. **Plugins & skills → Marketplaces:** check **Anthropic Directory** is listed.
2. **Plugins & skills → Inventory:** search for Kowalah and make sure the copy from
   **Anthropic Directory** is *Available to install* (its menu → **Default access**).
3. **Connectors → Add → Custom → Web:** add `https://mcp.kowalah.com/api/mcp`, named
   **Kowalah**. Making a plugin available doesn't add the connector it bundles. Skip
   this and the skills load, but every tool call fails.

On Enterprise, the plugin's **Group access…** limits it to particular groups, and custom
roles can set the connector to *Blocked* for everyone else. If your organisation once
uploaded the zip, set that copy to *Not available* so members don't see two.

**Then each member:**

1. **Customize → Plugins → Discover**, search for **Kowalah**, and click **Add**
2. Open the plugin, go to its **Connectors** tab, and connect **Kowalah**

| | From the Anthropic directory | Upload the zip |
|--|--|--|
| **How** | **Inventory** → Kowalah → **Default access** | **Add → Upload a plugin** with [kowalah-plugin.zip](https://github.com/kowalah-dev/kowalah-plugin/releases/latest/download/kowalah-plugin.zip), then **Default access** |
| **Access options** | *Available to install* or *Not available* | All four, including *Installed by default* and *Required* |
| **Updates** | Automatic | Manual: **Upload new version** when we ship |

> The zip exists because organisation-synced repositories must be private or internal,
> and this one is public so it can go to the plugin directory. Most organisations only
> need *Available to install*, so the directory route is the lighter one.

### Claude Pro or Max

1. **Customize → Plugins → Discover**, search for **Kowalah**, and click **Add**
2. Open the plugin, go to its **Connectors** tab, and add and connect **Kowalah**.
   Adding a plugin doesn't sign you in to anything.

Directory installs update automatically when we ship. You can also add this repository
as a marketplace: **Customize → Plugins → Add → Add marketplace**, paste
`https://github.com/kowalah-dev/kowalah-plugin`, leave **Sync automatically** on, then
**Sync**. On Team and Enterprise this only works if the owner lets members add their own
plugins, and the connector still has to be added by the owner.

### Claude Code

A plugin added in Claude syncs to Claude Code when you sign in with the same account.
To install from the command line instead:

```
/plugin marketplace add kowalah-dev/kowalah-plugin
/plugin install kowalah@kowalah
```

The marketplace is named `kowalah`, not `kowalah-plugin`. In Claude Code the skills are
namespaced: `/kowalah:marketing-team-context`, `/kowalah:inbound-response` and so on.

### Cursor

Kowalah ships a Cursor plugin from this repository (`.cursor-plugin/`): the same skills
and the same Kowalah connector.

- **Cursor Marketplace** (once listed): open **Customize**, search for **Kowalah**, select
  **Install**, and choose a project or user scope.
- **Cursor Teams, before then:** an admin can add this repository as a team marketplace:
  **Dashboard → Plugins & MCPs → Team Marketplaces → Add Marketplace → Import from Repo**,
  then paste `https://github.com/kowalah-dev/kowalah-plugin`.

When Cursor asks you to authenticate the Kowalah connector, sign in with your work email
address.

### Microsoft 365 Copilot

Kowalah is in the Microsoft 365 Copilot marketplace: a Copilot Chat agent, plus these same
skills and the same connector for Copilot Cowork. It is built from this repository's skills
but packaged separately.

- **Copilot Cowork:** [open Kowalah in Cowork](https://m365.cloud.microsoft/cowork#/extensions/plugins/P_596775ef-11f6-ea88-839c-aadf2015efdb),
  or find it under **Customize → Plugins**, and turn it on.
- **Copilot Chat:** add the Kowalah agent from the agent store.
- **If your organisation restricts apps,** your Microsoft 365 admin makes Kowalah
  available under **Settings → Integrated apps** in the Microsoft 365 admin centre.

### Then, whichever route

Connect with your work email address, since the domain is what places you in your
company's organisation. Run `/marketing-team-context` to set your team up. It also checks
which organisation you landed in, and whether it's your company's real organisation or a
new empty one. Full guide: [docs.kowalah.com](https://docs.kowalah.com/integrations/plugins/kowalah-plugin).

## Who it's for

**The marketing team leader** who wants to hit the number with the same team, and be the
one the CMO points to. They don't have time to redesign how the team works, so the plugin
starts from the project in front of them and brings what good looks like to it.

**Their team**, who do the work day to day and want a first draft that passes, not a blank
page. Everyone in the organisation can read
the team's context and processes. What they can change depends on their role, and where
they can't edit, they can propose a change instead.

## Skills

| Skill | What it does |
|---|---|
| `/kowalah:top-project` | What's the one thing I can help you with? Start here. Tell it the project at the top of your list and it gets to work, bringing in your team's context, what good teams do, benchmarks, templates and the right skill below. |
| `/kowalah:focus-and-coaching` | Where should your time go? What to focus on today, this week or this month, three things it can take off your plate, the goals for the quarter or the year, or coaching through a decision. Tied to your number, your goals and your projects. |
| `/kowalah:marketing-team-context` | Three questions to start (your role, your number, your top project), then the rest of your team's context only as the work needs it: what you sell, who owns what, your tools. Every other skill reads it first. Also connects Kowalah and checks which organisation you landed in. |
| `/kowalah:inbound-response` | How fast should we follow up leads, and who does it? Set up, improve or run inbound response and signal follow-up, from the form fill or buying signal to a meeting handed to sales. Replies to a lead and follow-ups on a signal are drafted for you to approve. |
| `/kowalah:lead-handoff` | Sales says our leads are rubbish. Agree what a good lead is, scoring both teams trust, the handoff and the feedback that comes back. |
| `/kowalah:pipeline-review` | Where are we against plan, and what do we do about it? A review that ends in decisions, built from your real pipeline, and the quarterly board update. |
| `/kowalah:marketing-plan` | Build next quarter's plan that finance will back: work back from the number to channels, budget and people, with the assumptions written down. Track spend against it each month. |
| `/kowalah:campaign-planning` | Plan a campaign that moves pipeline: who it's for, what it says, channels, cost, owners and how you'll know it worked. |
| `/kowalah:nurture` | What do we do with leads who aren't ready? Who goes in, what they get, and what brings them back to sales. |
| `/kowalah:event-programme` | Before, on the day and after: run an event that turns into pipeline, including the follow-up. |
| `/kowalah:target-accounts` | Run a programme for your top accounts with sales: which accounts, who in each, what you say. |
| `/kowalah:product-launch` | Launching something next month: the plan, the owners, and making sure sales and customers actually use it. |
| `/kowalah:win-loss-and-competitors` | Why do we lose, and to whom? Win-loss interviews, the readout and battlecards that stay current. |
| `/kowalah:customer-onboarding` | New customers take too long to get value: marketing's part in getting them to a first result, alongside customer success. |
| `/kowalah:churn-reduction` | Which customers are at risk, and who's ready to buy more? Spot risk early, treat renewal as year-round work, and grow the customers who stay, with customer success. |
| `/kowalah:positioning-and-messaging` | Is everyone saying the same thing about us? Set the positioning, pillars, proof points, voice and claims you don't make once, keep them current, and check work against them. Every other skill writes from what it stores. |
| `/kowalah:content-production` | Get more good content out without it all going through you: brief, draft, review, approval, publish, repurpose and measure, with owners and approval gates. |
| `/kowalah:customer-advocacy` | Case studies, references and reviews: find happy customers, ask at the right moment, get their approval and don't over-ask the same ones. |
| `/kowalah:marketing-requests` | Everyone wants something from marketing: intake, triage against the team's number, response times and a reasoned no. |
| `/kowalah:new-marketer-onboarding` | A new hire's first weeks, built from what the team keeps in Kowalah: what you sell, the number, who owns what and how each process runs. |
| `/kowalah:referrals` | How do we get more referrals? One owner across teams, the right contact named before anyone asks, the closest person makes the ask, and results reported in one place. |
| `/kowalah:customer-interviews` | When did we last talk to customers about why they bought? A standing interview programme by persona, covering buying, expanding, renewing and leaving, feeding positioning, win-loss and content. |
| `/kowalah:buyer-enablement-tools` | What do buyers find before they talk to us, and what can we give them to make the case internally? A buyer experience audit across AI assistants, search, reviews and the site, plus diagnostics and business-case tools built with sales, customer success and product. |
| `/kowalah:growth-experiments` | What should we test next to grow pipeline? A small rotating team that scores ideas, runs tests, keeps the winners and stops the rest. |
| `/kowalah:sales-plays` | How do we get sales to actually use what marketing makes? Small plays for specific buyer and seller situations, in the flow of work, measured by what changes. |
| `/kowalah:website` | Who owns the website, and is it doing its job? Page owners, how changes get in and published, a monthly review, and copy that matches your positioning. Not SEO or conversion craft. |
| `/kowalah:spot-ideas` | Talk through your team's work and find where AI would help you hit your number, starting from what you already run and what already exists. |
| `/kowalah:outcomes` | Record what your team's AI work has delivered, on the step it happened in and against the goal it counts towards, and report it honestly: verified apart from claimed, recurring apart from one-off. |
| `/kowalah:raise-idea` | Raise an idea properly: check what exists, say what it would move, score it, and put it on your organisation's backlog. |
| `/kowalah:expert-help` | Need a person? Ask Kowalah for an expert to do one tightly scoped piece of work, or for a forward-deployed marketer, sales leader or engineer to work with your team. Also where to report something broken or suggest an improvement to Kowalah. You see the message before it's sent. |

You don't need to know which skill to use: say what you're working on and the right one
picks it up. The slash commands are there when you want to be explicit.

## How the skills work

**Start from the work, not the process.** Every skill opens with the job in front of you,
whenever it's due ("help with this one"): the campaign plan, the reply to the lead, the
January event. Setting up how the team does it every time, or improving it, comes after,
when you want it.

**What good looks like comes with it.** Behind each skill is Kowalah's reference for that
work: the steps good teams follow, a KPI for each, benchmarks with their source and the
common ways it goes wrong. If your team already has its own way, that comes first. Where
there's no reference yet, the skill says so and works from how you do it today. With your
other connectors (CRM, marketing automation, analytics, intent, enrichment), it reads your
real numbers.

**What worked is kept.** After a win, the skill offers to keep how you did it and what it
delivered, so next time is faster, the rest of the team does it the same way, and the next
person to join starts from there. You never have to sit down and map a process.

**Context first.** Every skill reads the team context before it asks anything, and asks
only for what's missing.

**Nothing goes out without a yes.** Drafts are shown, never sent. Nothing is written to
your CRM or saved in Kowalah until you've seen it.

**Benchmarks are reference points, not targets.** Each comes with its source and the date
it was checked. Where there's no reliable benchmark, the skills say so. A missing number is
a finding, not a zero.

## What's in here

```
.claude-plugin/
  plugin.json          Claude plugin manifest
  marketplace.json     Claude marketplace manifest — lets this repo be added directly
.cursor-plugin/
  plugin.json          Cursor plugin manifest
  marketplace.json     Cursor marketplace manifest
  mcp.json             The same Kowalah server, in the shape Cursor reads
assets/                Plugin icon for Cursor and Codex
.mcp.json              Registers mcp.kowalah.com as an authenticated HTTP connector
skills/                Thirty skills, one directory each. `marketing-team-context` also
                       covers connecting and troubleshooting
```

The MCP server itself is not in this repo — it's a remote HTTP connector at
`mcp.kowalah.com`, built and operated by Kowalah. This plugin registers it and adds the
skills that use it. Claude, Cursor and Microsoft 365 Copilot share the same skills and
server.

## Tools this plugin connects to

Read: `kowalah_get_context`, `kowalah_find_reference_map`, `kowalah_get_reference_map`,
`kowalah_get_operating_model`, `kowalah_get_operating_model_unit`, `kowalah_get_process`,
`kowalah_get_goals`, `kowalah_get_numbers`, `kowalah_get_systems`, `kowalah_get_ai_estate`, `kowalah_get_vision`,
`kowalah_get_update`, `kowalah_find_person`, `kowalah_find_accelerator`,
`kowalah_list_ideas`, `kowalah_search_docs`

Write: `kowalah_update_context`, `kowalah_adopt_reference_map`, `kowalah_save_process`,
`kowalah_save_process_step`, `kowalah_save_process_step_eval`, `kowalah_propose_redesign`,
`kowalah_propose_process_change`, `kowalah_save_number`, `kowalah_record_reading`,
`kowalah_save_goal`, `kowalah_save_outcome`, `kowalah_save_person`, `kowalah_create_idea`,
`kowalah_contact_us`

All writes are permission-checked against the caller's role and position in the
organisation. Where someone can't edit something directly, the tools route them to a
proposal instead of refusing. The skills read your CRM and other tools through their own
connectors; they never copy that data into Kowalah.

## Data and privacy

The connector authenticates via OAuth and scopes every query to the organisations the
signed-in user is an accepted member of. Clients never see other clients' data, and several
internal fields are stripped before anything reaches Claude. One tool, `kowalah_contact_us`,
sends Kowalah's team a message: only the words you approved, with your name, email address
and organisation. `kowalah_search_docs` sends the search words, and nothing about you, to
Mintlify, which hosts our docs. See
[kowalah.com/privacy-policy](https://www.kowalah.com/privacy-policy).

## Support

Stuck? Start with [troubleshooting](https://docs.kowalah.com/get-started/troubleshooting), or
ask Claude how to do something in Kowalah and it searches the docs for you.

Issues with the plugin: tell Claude ("tell Kowalah this is broken"), or open an issue on this
repo.
Anything about your Kowalah account: your Kowalah team.

MIT licensed.
