# Vault Town: your notes as a village, your AI agents as villagers

A prompt that has your AI coding assistant build a small 3D island village in your browser. Each top-level folder of your notes is a building, and each AI chat or helper is a villager who walks to the folder it is working in. It runs on your own computer and only ever reads your notes.

It also plans for a shared world: an invite-only server where each person's town appears as its own island on one sea.

## Who it is for

Anyone who runs AI agents on a folder of notes and wants to see at a glance what each one is doing, and which one is waiting for an answer.

## What you need

- An AI coding assistant that can write and run code (Claude Code, Codex or similar)
- [Bun](https://bun.sh) 1.4 or newer (the assistant asks before installing it)
- A folder of Markdown notes, such as an Obsidian vault. Without one, it builds a small mock vault
- A few hours across several sessions: the prompt builds in four phases and waits for your go between them

## What is in this kit

| File | What it is |
|---|---|
| [setup-prompt.txt](setup-prompt.txt) | The prompt you send to your assistant |
| [event-protocol.md](event-protocol.md) | The exact event format, routes and hook table. Every town speaks this, so towns stay compatible |
| [shared-world-plan.md](shared-world-plan.md) | The plan for the shared world and the format a town uses to join it |

## How to use it

1. Make an empty project folder outside your notes folder and open your assistant there.
2. Give it all three files: paste `setup-prompt.txt`, and attach or paste the two context files.
3. Answer its five questions.
4. After each phase, read its report and look at the page before you say go.

## What to expect

- Everything is written in TypeScript.
- Your notes are never changed. Saved data goes in a folder outside them.
- Nothing leaves your computer. The "Share my island" switch is off by default, and without a shared-world server it does nothing.
- Your town will be plainer than a long-developed one, and it will differ from anyone else's: the prompt sets the rules and the formats, and your assistant makes the rest.

## The shared world

The server that joins towns into one world is not built yet, so the format in `shared-world-plan.md` is a draft and may change. What it will send, once you switch it on: your island's name, how many buildings and homes it has, and where your villagers are and their status. Folder names are off by default. Note titles, paths and anything you typed are never sent.
