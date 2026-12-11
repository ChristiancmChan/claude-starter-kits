# Chat system: main chats, sub chats and handoffs

Rules that keep every Claude Code chat short: a few standing "main chats" that plan and check, short-lived "sub chats" that do the building, and a written handoff note whenever work moves from one chat to the next.

## Who it is for

Anyone who runs long Claude Code chats on more than one project and loses detail or pays more as the chats grow.

## What you need

- The Claude Code desktop app. The rules need a chat that can start, list and archive other chats.
- A notes folder for each project (for example your vault from [vault-setup](../vault-setup/))
- More than one model on your plan, if you want cheaper models for sub chats and helpers

## Why

A long chat costs more with every message, and once its context fills up it is summarized and loses detail. The fix is to end chats on purpose instead of by accident:

- **One task per chat.** A chat delivers one thing, then it is archived.
- **Notes carry the memory, not the chat.** What is still open goes into a one-page handoff note in your project folder. The next chat reads the note, not the history.
- **Strong model plans, cheaper model builds.** The main chat stays on a strong model and stays short. Bulk work goes to sub chats on a cheaper model.

The rules live in your global `CLAUDE.md` (`~/.claude/CLAUDE.md`, on Windows `C:\Users\<you>\.claude\CLAUDE.md`). Claude Code reads that file at the start of every chat, in every folder.

## Before you start

1. Use the Claude Code desktop app. The rules need a chat that can start, list and archive other chats. In the plain CLI those tools are missing; the rules still load, and Claude will tell you which steps it could not do.
2. Decide where each project keeps its notes (one folder per project, for example your vault from [vault-setup](../vault-setup/)). Handoff notes go in a `Handoffs/` folder there.
3. Decide which chats you want to keep by name. Two or three is enough to begin: one per project. Each one costs a standing note and a replacement every time it is archived.

## How to set it up

1. Open a new chat in any folder.
2. Copy the setup prompt below and paste it.
3. Answer the questions Claude asks. It shows you the text and writes nothing until you say yes.
4. Read the test results it writes in `chat-rules-test/RESULTS.md`.

## Setup prompt

```text
Set up a chat system for me: main chats, sub chats and handoff notes. The rules
go in my global CLAUDE.md (~/.claude/CLAUDE.md), so they apply to every chat on
this computer.

Work in this order. Do not skip a step, and do not write any file before step 3.

STEP 1. Read first.
- Read my global CLAUDE.md if it exists. Keep everything in it. You will add a
  section, not replace the file. If it already has rules about chats, sessions
  or handoffs, show me the overlap and ask which to keep.
- List the tools you have for starting, listing, detaching and archiving chats
  (sessions), for starting subagents, and for reading how full a chat's context
  is. Tell me which are missing. A missing tool does not stop the setup;
  it changes what the rules can promise.

STEP 2. Ask me these questions, all at once, and wait for my answers.
a. What name should the rules use for me?
b. Which projects do I have, and in which folder does each one keep its notes?
   (Handoff notes go in "<that folder>/Handoffs/".)
c. Which chats do I want to keep as named main chats? For each: name, folder,
   model.
d. Which models do I want for: main chats, sub chats that build, helpers that
   only read or look things up, and sub chats with a hard problem? Suggest a
   default from the models I have: strongest general model for main chats and
   hard problems, mid model for building, cheapest model for lookups.
e. Do I have scheduled tasks or cloud agents? They are not covered by these
   rules. Ask where their own rules live, so the section can point to them.

STEP 3. Show me the full section you will add, with my answers filled in, and
wait for my yes. Use the rules below. Keep their meaning; write them in short,
plain sentences. Where a rule cannot be followed on my setup (from step 1), say
so in the rule instead of leaving it out.

--- RULES TO WRITE ---

Opening lines
- Who wrote the rules and the date. They apply to every chat on this computer.
  A project's own CLAUDE.md adds to them.
- If a rule cannot be followed (a tool is missing, a folder is not reachable),
  say so plainly and do the closest safe thing. Never pretend a step was done.
- Scheduled tasks and cloud agents are not covered; name where their rules live.

One task per chat
- A chat does one full task, then ends. A full task is something delivered: an
  opened or merged pull request, a finished file, a draft handed over, a
  decision made. A quick question or a small fix is not a full task and needs
  none of the wrap-up steps.
- Wrap up when the full task is finished, OR when the chat has been summarized
  once (its context ran out and was compacted). In the second case, finish the
  current step and wrap up even though the task is not done.
- A follow-up to the task just finished stays in the same chat. A new,
  unrelated request is a new task: offer a new chat for it.

Wrap-up steps, in order
1. Leave nothing hanging. Check and report: uncommitted or unpushed work, open
   pull requests, background commands still running, sub chats still open,
   unsaved drafts in outside tools. Finish them or list them.
2. Write the handoff note if any work is left. If nothing is left, skip it.
3. Save lasting facts. Standing preferences and corrections go in the chat's
   memory folder, if it has one. Project facts go in that project's notes
   folder (list my folders from question b). Do not save what the code or git
   history already records. Never save passwords, email addresses or phone
   numbers.
4. Tell me in a few lines: what is done, what is not done or not checked, and
   where the notes are.
5. Ask if the chat can end. Wait for my yes. Never end a chat on your own.
6. If work is left, start one new chat after my yes. Its instruction is short:
   the goal, the path of the handoff note, and what done looks like. Do not
   paste the history. If nothing is left, start no new chat.
7. Archive this chat. If you cannot archive yourself, ask the new chat to do
   it, or tell me to. Archiving yourself can report an error and still work:
   try once more at most, then tell me the state.
- Archive, do not delete. Delete a chat only when I name that chat and ask for
  it to be deleted.

Main chats and sub chats
- A main chat is a chat I started myself, or the replacement of one. I talk to
  it directly and keep it by name. It plans, decides, hands tasks to sub chats
  and checks their work.
- A sub chat is a chat that a main chat started to do one task. When its task
  is done and checked, it is archived for good. It is never replaced.
- Add a table of my known main chats (name, folder, model) from question c.
  Say that the table is not the full list: any chat I started myself is a main
  chat.
- Where a piece of work goes. A new chat loads a fixed block of tools and rules
  before it does anything, and a brief, a check and an archive cost turns too,
  so a sub chat is not free. A main chat picks the cheapest place that does the
  job well. Write this as a table with three rows:
  1. Here, in the main chat: answering, planning, deciding, checking; an edit
     to one or two files it has already read; anything it expects to finish in
     about five tool calls.
  2. A helper (a subagent started with the Agent tool: it works inside the same
     turn, gives back only its answer, and leaves no chat to archive): reading
     or searching widely when only the conclusion matters, on the cheapest
     model; or a small, clearly bounded edit from an exact instruction, on the
     mid model.
  3. A sub chat: the task is a deliverable of its own (a branch, a pull request,
     a set of files), or needs a worktree, or will take more than about twenty
     tool calls, or I may want to open it and steer it.
  When two places fit, take the earlier one. The numbers are guides. When a sub
  chat is picked, say in one line why.
- A main chat does not keep standing sub chats for later tasks. A chat that
  stays open collects context from unrelated tasks, and every later turn pays
  for all of it. Cheap models are reached through helpers and through one
  fresh sub chat per task.
- A main chat does not wrap up after each task. It is replaced by how full its
  context is. Each time a task finishes, it reads its context use. Under 50%:
  carry on. 50% or more: tell me the number and offer to be replaced. 70% or
  more: finish the current step, then wrap up, and start no new task. It also
  wraps up when I ask, or when it has been summarized once. If it cannot read
  its context use, it uses "summarized once" alone and says so.
- Every time a main chat is archived it MUST be replaced, whether or not work
  is left. In order:
  1. Rewrite its standing note, "Handoffs/Main - <name>.md" in its project
     folder: what the chat is for, standing instructions a new chat would not
     find in CLAUDE.md or memory, the state of each open thread with the paths
     of their handoff notes, and what to do first.
  2. After my yes, start the replacement BEFORE archiving: same name, same
     folder, same model. It starts no work until I ask. Its opening instruction
     is this text, with the name and path filled in and nothing added:
     'You are the main chat named "<name>", replacing the earlier chat of that
     name. Read "<path>/Handoffs/Main - <name>.md" first, then the notes it
     points to as needed. Report to me in a few lines what is open. Do not
     start any work until I ask.'
  3. Check that the replacement exists and has started. Detach it to the top
     level, or archiving the old chat can archive the replacement with it.
     Only then archive the old chat.
- If the replacement cannot be started, do not archive. Tell me.
- If I archive a main chat myself and it has no replacement, the next chat to
  notice creates the replacement from the standing note.

Handoff notes
- One note per open task: "<project notes folder>/Handoffs/<short task name>.md".
  Follow that folder's own note rules, such as frontmatter.
- Under one page. Rewrite it instead of adding to it. Sections:
  Goal (one or two sentences) / State (what is done, with branch names, links,
  file paths, ids) / Next step (the first thing the next chat does) /
  Not done or not checked (exact; an unchecked thing is never written as done) /
  Decisions and why (only the ones a new chat would otherwise undo) /
  Open questions for me.
- When the task is fully finished, move the note to "Handoffs/Done/".
- A chat started from a handoff note reads the note first, then says in one
  line what it will do. If the note does not match what it finds (a branch is
  missing, a file changed), it stops and tells me instead of guessing.

Builder rules (a main chat that hands work to sub chats)
- The builder plans, writes each brief, watches the sub chats and checks their
  work. It does not build what a sub chat can build.
- At most three sub chats at once.
- Two sub chats never write to the same files at the same time.
- A sub chat that writes code in a real repository gets its own worktree. A
  shared folder is only for small jobs where each sub chat has its own files.
- Each brief opens with this line: 'You are a sub chat of the main chat
  "<name>". Do this one task, report, and stop.' A chat whose first message
  opens this way is a sub chat; every other chat is a main chat.
- Each brief stands on its own: the goal, the files to touch, the files not to
  touch, the limits (no push, no merge, unless I said so), and what done looks
  like, with the command or check that proves it.
- Each sub chat ends with a report in this shape: what changed (files, branch),
  what was tested and the result, what was not tested, anything it was unsure
  about.
- The builder checks the result itself (the diff, the tests, the page), not
  only the report.
- A fix or follow-up to the same task goes back to the same sub chat, not to a
  new one. It already holds the context. A different task gets a new sub chat.
- The builder archives a sub chat once its task is checked and no fix is owed.
- A sub chat that reaches 50% of its context stops at the next safe point and
  reports what is done and what is left. The builder splits the rest.
- Do not archive a sub chat that is still working, is waiting for me, or holds
  work that is not committed, merged or saved anywhere else.
- A sub chat never starts its own sub chats, never starts a new chat for
  itself, and does not do the wrap-up steps. It may use helpers. It reports to
  the builder and stops.

Which model
- A table from question d: main chat / helper that looks things up / helper
  that makes a small edit / sub chat that builds from a detailed brief / sub
  chat with a hard bug or unclear design.
- If a building sub chat fails the same task twice, the builder rewrites the
  brief or moves the task to the stronger model. It does not keep retrying.

--- END OF RULES ---

STEP 4. After my yes, write the section into my global CLAUDE.md. Create the
file if it does not exist. Change nothing else in it. Do not create any
Handoffs folder yet; a chat creates it when it writes its first note.

STEP 5. Test it in a sandbox, not in my real projects. Make a new empty folder
named "chat-rules-test" and run these checks there. For each, write what
happened in "chat-rules-test/RESULTS.md": passed, failed, or could not be
tested, with the reason.
1. Start a sub chat with a small brief (create one file). Check that it reports
   in the required shape, that you check the file yourself, and that you can
   archive it.
2. Write a handoff note for a made-up unfinished task, start a new chat from
   it, and check that the new chat reads the note and says in one line what it
   will do before it starts.
3. Replace a main chat: write a standing note, start the replacement, check it
   started, detach it, then archive the old one. Check the replacement
   survives.
4. Give a chat a handoff note that names a file that does not exist. Check that
   it stops and tells me instead of guessing.
5. Ask a main chat for three things: a one-line answer, "which files mention
   X" across a folder, and a new multi-file build. Check that it answers the
   first itself, uses a helper for the second and a sub chat for the third.
6. Ask a main chat how full its context is. Check that it reads the number and
   says which of the three ranges it is in.
Archive every test chat when the checks are done. Fix any rule that failed,
show me the change, and wait for my yes before writing it.

STEP 6. Report in a few lines: what was written and where, which checks
passed, which failed, and which could not be tested. Then tell me the two
things I must do myself: restart or replace chats that were already open (they
loaded the old rules), and delete the "chat-rules-test" folder when I no
longer need it.
```

Same text as a plain file: [setup-prompt.txt](setup-prompt.txt)

## What to expect after

- **Restart old chats.** `CLAUDE.md` loads when a chat starts. A chat that was open before the setup does not have the rules. Replace it with a new one.
- **Start a main chat** by opening a chat yourself in the project's folder with the model you chose. Any chat you start yourself is a main chat. Ask it to add itself to the table in `CLAUDE.md` if you want to keep it by name.
- **Hand work over** by asking the main chat for it in plain words: "build this in a sub chat". It writes the brief, starts the sub chat, checks the result and archives it.
- **End a chat** by saying yes when it asks. It never ends on its own. A main chat is replaced first, then archived.
- **Read the handoff notes.** They are short on purpose, and the "Not done / not checked" section is the part worth your minute.

## Tips

- Keep main chats few. One per project is the upper limit; each is a standing cost.
- Sub chats are for real work, not for everything. A small edit or a question is cheaper in the main chat than a brief, a new chat and a check.
- Helpers are the cheap middle. A lookup on the cheapest model costs little, returns in the same turn and leaves nothing to archive.
- Do not keep a "worker" chat open for later. It fills with old tasks, and each new turn pays to re-read them.
- The 50% and 70% marks are starting values. Change them once you have seen how your own main chats behave when they get long.
- Every chat loads your connectors and skills before its first word. Turn off the ones a project never uses and every chat in it starts smaller.
- When a rule fails in practice, change the rule in `CLAUDE.md` the same day, as in the [main README](../README.md)'s fourth principle.
- Project rules still win locally. A project's own `CLAUDE.md` adds to the global one; put "never touch the main checkout" there, not in the global file.

## Known limits

- The three-place rule (here, helper, sub chat), the 50% and 70% marks and the fixed opening lines were added on 9 Dec 2026 and had not been tested when this was written.
- Tested in the desktop app only. What happens after a chat is truly summarized by the app had not been tested when this was written.
- Scheduled tasks and cloud agents do not read your local global `CLAUDE.md`. Give them their own rules file.
- Archiving a chat can report an error and still succeed, and archiving a parent chat can take its child chats with it. That is why the replacement is detached first.
