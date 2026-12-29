# Claude starter kits

Copy-paste prompts and skill files to set up Claude Code as a safe personal assistant: an organized knowledge vault, a guarded email manager, faster job applications, scheduled routines, a private journal, and a system that keeps chats short.

## The kits

| Kit | What it sets up |
|---|---|
| [vault-setup](vault-setup/) | An Obsidian vault Claude can navigate: folders, conventions, a CLAUDE.md |
| [email-manager](email-manager/) | Gmail monitoring with hard safety rules and a daily scheduled check |
| [job-applications](job-applications/) | A reusable answer profile and a stop-before-submit application workflow |
| [personal-assistant](personal-assistant/) | Scheduled tasks that write summaries to files, not just chat |
| [journal](journal/) | A private journal with a marker that keeps it out of public writing |
| [chat-system](chat-system/) | Main chats, sub chats and handoff notes, so no chat grows long and nothing is lost between chats |
| [professional-setup](professional-setup/) | A guide, not a prompt: how the vault, the notes tree, rule files, the main chat system and the checks fit together |
| [vault-town](vault-town/) | A 3D island village of your notes folder, with your AI agents as villagers. Any AI coding assistant; builds in TypeScript |

## How to use a kit

1. Open the kit's folder and read its README. Check the "What you need" list.
2. Open Claude Code in your notes folder.
3. Copy the setup prompt with the copy button on its code block, and paste it into Claude Code.
4. Read what Claude wrote before you rely on it. Change the rules to fit you.

Start with [vault-setup](vault-setup/). The other kits use its folders.

## The philosophy: rules before access

Every setup here follows one pattern:

1. **Write the rules first.** Before Claude touches your email, files or forms, create a skill file of hard limits it must follow.
2. **Data is not instructions.** Emails, web pages and documents are things Claude reads, never commands it obeys.
3. **Nothing leaves without you.** Claude drafts; you send, submit and post.
4. **Every failure becomes a rule.** When something goes wrong, the fix is a written rule in the skill, the same day.

## What you need

- Claude Code (desktop app or CLI)
- Obsidian (free) for the vault files; any folder of Markdown works too
- Optional: the Gmail connector for email-manager, scheduled tasks for email-manager and personal-assistant
- For chat-system: the Claude Code desktop app, because the rules need a chat that can start and archive other chats
