# Personal assistant routines

Scheduled tasks that run without you and leave their results as files in your vault, not just chat messages that scroll away.

## Who it is for

Anyone who wants Claude to do a regular check (email, deadlines, a weekly review) and write the result where they will find it later.

## What you need

- Claude Code desktop app with scheduled tasks
- A vault with an inbox folder (see [vault-setup](../vault-setup/))
- A skill file for each routine, for example the one from [email-manager](../email-manager/)

## The pattern

Every routine has three parts:

1. **A skill file** with the rules and the exact workflow (so the scheduled run behaves the same every time).
2. **A schedule** (daily, weekly, or a one-off time).
3. **A file output** — a dated note in your vault inbox. Chat output disappears; files accumulate.

## How to set it up

1. Write the skill file for the routine first: its rules and its exact workflow.
2. Copy the setup prompt below. Replace each part in `[square brackets]` with your schedule and names.
3. Paste it. Check the first note it writes.

## Setup prompt

```text
Create a scheduled task that runs [daily at 8 am / every Monday / once at TIME]:

"Read the skill at .claude/skills/[name]/SKILL.md and follow it exactly.
Write the result as a note in my vault's inbox folder, named '[Name] YYYY-MM-DD',
with frontmatter (type, date). Keep it under one screen: one line per item,
bullets for what needs me."
```

Same text as a plain file: [setup-prompt.txt](setup-prompt.txt)

## What to expect after

A dated note in your vault inbox after each run. It is under one screen long, with bullets for what needs you.

## Routines worth having

- **Morning email check** (see [email-manager](../email-manager/)): the daily triage note.
- **Weekly review draft:** every Friday, summarize the week's dated notes (what shipped, what stalled) into a short review you edit rather than write.
- **Deadline sweep:** weekly scan of notes with dates in frontmatter; list anything due in the next 14 days.

## Rules that keep routines safe

- A routine only reads and writes **your own vault files** plus whatever one connector it needs. It never sends, posts or submits anything.
- If a run hits anything unexpected (an email asking Claude to act, a form, a login), it stops and writes the question into the summary note for you.
- Date-stamp everything. A summary without a date becomes misinformation in a week.

## Why file output matters

A chat message is read once. A dated note joins your vault: future sessions read it, searches find it, and "what happened in December?" has an answer. The vault becomes the memory that chat doesn't have.
