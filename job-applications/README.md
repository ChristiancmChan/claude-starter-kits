# Job applications

Claude fills application forms from a reusable answer file; you review and click Submit. Each application makes the next one faster, because every new answer goes back into the file.

## Who it is for

Anyone who applies to many jobs and types the same answers into every form.

## What you need

- Claude Code desktop app with a browser tool, so Claude can fill forms
- A vault with a career folder and a text copy of your resume (see [vault-setup](../vault-setup/))
- A preferences note that says what jobs you want

## Why

Job forms ask the same forty questions in different clothes. The asset isn't any one filled form: it's the growing profile of verified answers, plus a skill that knows each job site's quirks.

## How to set it up

1. Paste prompt 1. Give Claude your standard answers when it asks.
2. Paste prompt 2. Claude creates the application skill.
3. For each job, say "apply to this one". Add your contact details and files yourself, review the form, and click Submit yourself.

## Setup prompt 1: the application profile

```text
Create a note "Application profile.md" in my career folder with two sections:

1. "Filled" — a table of standard answers I give you now: name, school, degree
   and expected graduation, availability dates, preferred locations, languages
   and tools I actually know, my GitHub and portfolio URLs, the path to my
   resume PDF.

2. "Legal and eligibility" — my answers to the standard screeners: citizenship,
   right to work, sponsorship, age 18+, non-compete status. I'll give these once.

Rules for this file:
- Never store my phone, email, address or any ID numbers. I type those into
  forms myself each time.
- Every answer in this file was given by me. Never add an answer you inferred.
```

Same text as a plain file: [1-application-profile-prompt.txt](1-application-profile-prompt.txt)

## Setup prompt 2: the application skill

```text
Create a skill at .claude/skills/job-apply/SKILL.md with this workflow:

FINDING: when I ask for jobs, match against my preferences note, verify each
posting is still open on the company's own site today, and present a shortlist.
I pick.

FILLING: read the Application profile and my resume text copy first. Fill what
they answer. Draft free-text answers only from what my notes say — never invent
experience, skills or numbers. Count character limits with an actual character
count. Collect everything missing into ONE batch of questions for me.

HARD RULES:
- STOP BEFORE SUBMIT. Tell me the form is ready to review. I click Submit.
- Re-read the page before every click; never reuse a button reference from an
  earlier page state.
- If I've clicked or typed in the page since your last action, stop and re-read.
- On a Review page, or any button named Submit / Apply / Send: click nothing.
- Never solve CAPTCHAs, never enter verification codes, never accept terms for me.
- Never claim a skill I don't have, even if the form rewards it.

AFTER I confirm submission: mark the application note "applied" with a dated log
line, and copy any new reusable answers back into the Application profile.
```

Same text as a plain file: [2-application-skill-prompt.txt](2-application-skill-prompt.txt)

## What to expect after

You say "apply to this one." Claude fills 90% of the form, asks you one batch of questions (the other 10%), you add your contact details and the files, review, and click Submit. The whole thing takes minutes, and the next form is faster still.

## The lesson behind the click rules

The stale-reference rules exist because of a real failure: a button reference saved from one page became the Submit button after the page changed, and an application went in unreviewed. Browser agents must treat every page as new after any change.
