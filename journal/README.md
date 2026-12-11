# Private journal

A feelings journal inside the vault that Claude can help you write, and that is walled off from everything Claude writes for other people.

## Who it is for

Anyone who uses Claude for both private writing and public writing (applications, posts, bios) and wants the two kept apart.

## What you need

- Claude Code (desktop app or CLI)
- A vault with a `CLAUDE.md` and an about-me folder (see [vault-setup](../vault-setup/))

## Why

If Claude helps with both your journal and your public writing (applications, posts, bios), the two must never mix. The wall is a marker in the files, plus a rule in `CLAUDE.md` that enforces it.

## How to set it up

1. Open Claude Code in your vault folder.
2. Copy the setup prompt below and paste it.
3. Test the wall once (see "The one rule that matters").

## Setup prompt

```text
Create a "Journal" folder in my about-me section with:

1. A hub note "Journal.md" with frontmatter including "private: true" and a
   warning block at the top: PRIVATE — never used in applications, posts, or
   anything written for others.

2. A template "Journal entry.md" with frontmatter (type: journal, date, mood,
   private: true) and sections:
   - How I feel
   - What happened
   - What I'm holding on to
   - Images and lines (phrases worth keeping for creative writing)

3. Add a rule to CLAUDE.md: notes marked "private: true" or PRIVATE are never
   quoted, paraphrased or used in anything written for other people, unless I
   say so for that specific piece.

Entries are written in my words, first person. When I paste a conversation or
voice note, turn it into an entry in my voice — feelings first, then what
happened, then what I'm holding on to. Other people's private details stay out:
what they meant to me, not their business.
```

Same text as a plain file: [setup-prompt.txt](setup-prompt.txt)

## What to expect after

- A "Journal" folder with a hub note and an entry template, both marked private.
- A new rule in `CLAUDE.md` that keeps private notes out of anything written for others.

## Using it

- Write entries yourself, or paste a conversation and let Claude shape it.
- The "Images and lines" section is the creative payoff: when you want a poem or personal essay later, Claude draws from your own phrases instead of inventing feelings.
- Name entries `YYYY-MM-DD Short title.md` so they sort by date.

## The one rule that matters

The PRIVATE marker must mean something. Test it once: ask Claude to write a cover letter, and check it doesn't reach for journal material. If your `CLAUDE.md` rule is in place, it won't.
