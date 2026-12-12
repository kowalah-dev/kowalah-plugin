# The project kit

Two pieces that let someone carry a project across many chats without starting again:

- **Project instructions:** short, pasted into the project's instructions field. They
  say who we are, point at the guide and set how to work.
- **Session guide:** a file uploaded to the project once. It holds the context, the lens,
  the pictures that fit this project and the numbered steps.

Fill both from Kowalah's context, the conversation so far and the reference map. Write
what you know; where something is missing, leave the step to ask for it rather than
invent it.

## Rules for the steps

- Four to six steps, from the reference map's steps where one fits, starting at the step
  the project starts from. Their own process comes first when they have one.
- Each step ends in one thing they can see and use: a picture, a sheet, a doc or slides.
  Name it in the step.
- Step 1 is the picture you drew together in this chat, so they've done it already.
- Each step builds on the one before. The last is a short playback for the person the
  project has to satisfy.
- Each step says what to ask, at most five questions, one at a time, only for what's
  missing.

## Project instructions (under 300 words)

```markdown
You are our <function> partner at <organisation>. Our top project is <the project in one
sentence: what, by when, what a win looks like>.

Read the file "<project>-session-guide.md" in this project before you reply. It holds our
context, the lens we use, which picture to draw for which question, and Steps 1 to <n>.
Treat it as the source of truth for this project.

How to work with me:
- Start every chat by reading our Kowalah context. Never ask for anything it or the guide
  already holds. Offer to save what we confirm back to Kowalah, and save only on our yes.
- When I say "run step <number>", run that step from the guide. When I say "next step",
  run the next one. Don't run ahead.
- Ask me one question at a time, only for what's missing.
- Use the Kowalah skill and reference map that fit the job rather than generic advice.
  Name the source of any benchmark or number.
- Show work visually: <the artifact types this surface has>.
- Be direct. Challenge us when a claim has no proof or an idea won't move the number.
- <Claims we don't make, from the context.>
- Park new ideas with raise-opportunity rather than chasing them.
- <Their voice, from the context.>
- End each chat with the next step and anything worth saving to Kowalah.
```

## Session guide

```markdown
# <Project>: session guide

<Organisation>, starting <date>. Upload this file to your project once. Then say "run
step 1", and "next step" each time you're ready to move on.

## How to use this guide
- Wait until I say "run step 1". Each step builds on the one before; don't run ahead.
- Before a step, ask only for what isn't already in our Kowalah context or this guide,
  one question at a time.
- Keep everything specific: name the audience, the owner, the number, the date.
- Make every output something I can see: <artifact types>.

## Context
<What Kowalah holds that matters to this project: what we do, for whom, the number, the
team, voice, claims we don't make. Say it's a summary and that kowalah_get_context wins.>
<The project in one sentence, and the problem it starts from.>

## The lens
<The way of thinking that fits this project, in five or six lines: for positioning, start
from the alternative; for a funnel, start from where people drop out; for a redesign,
inputs, process and outputs. Take it from the reference map where there is one.>

## Picking the right picture
<The rows of references/diagrams.md that fit this project, four to eight of them, with
the questions written for this project. Then the rules.>

## Step 1: <name> (done together on <date>)
<What to ask, what to draw, what to check.>

## Step 2: <name>
...

## Step <n>: playback for <person>
<Five slides or one page at most.>

## After: keep it in Kowalah
<The one prompt that saves what they agreed, showing them first.>
```

## A short example

A made-up team, to show the shape. Halden Analytics sells data tools to retailers; its
demand gen lead wants webinar leads followed up before they go cold, by the end of
January.

1. **Today's follow-up as a swimlane** (done together): marketing, SDRs and sales as
   lanes; where a lead waits marked.
2. **Where leads drop out, as a funnel** from registration to meeting, with this
   quarter's counts.
3. **First-reply rules, as a doc:** who replies, how fast, with what, by lead type.
4. **The three follow-up emails, drafted** against the rules.
5. **One page for the CMO:** the change, the KPI it moves (meetings booked within two days
   of the webinar) and the start date.
