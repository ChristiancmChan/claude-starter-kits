# Vault Town: local event protocol

Context file for the [setup prompt](setup-prompt.txt). It describes the local town's types and routes, taken from the working town. Put the types in `shared/protocol.ts`. The server, the page, the hook and the tests all import them from there.

## An agent's event

```ts
export const PROVIDERS = ["anthropic", "google", "openai", "custom"] as const;
export const STATUSES = ["idle", "thinking", "working", "needs_approval", "error", "done"] as const;
export type Provider = (typeof PROVIDERS)[number];
export type Status = (typeof STATUSES)[number];

export type AgentEvent = {
  ts: string;        // ISO 8601 with a timezone; the server stores it in UTC
  agent_id: string;  // 1-64 of A-Z a-z 0-9 . _ -
  provider: Provider;
  status: Status;
  target: string;    // a path inside the notes folder, with forward slashes; "" for none. At most 512 characters
  summary: string;   // a short fixed phrase, never typed text. At most 500 characters
  sender?: string;   // only on a helper's events: the agent_id of the chat that started it
};

/** One line of agent-events.jsonl. */
export type LoggedEvent = AgentEvent & { id: number; received_at: string };
export type TargetRef = { kind: "building" | "district" | "none"; id: string | null };
export type HistoryEvent = LoggedEvent & { target_ref: TargetRef };
export type Agent = Omit<HistoryEvent, "id">; // an agent's latest event is its state
```

Validation on `POST /events`. Refuse with status 400 and one plain sentence:

- The body must be an object with no unknown fields.
- `ts` must be a real date and at most 5 minutes in the future.
- `agent_id`, `provider`, `status`, `target`, `summary` and `sender` must meet the limits above.

The server resolves `target` to a `target_ref`: a note that is a building, a top-level folder (a district), or none.

What each status means in the town:

| Status | The villager |
|---|---|
| `thinking` | stands where it is, thinking |
| `working` | walks to the building of its target and works there |
| `needs_approval` | waits for the user: mark at its door, counted in the badge |
| `error` | its turn stopped on an error: shown like `needs_approval` |
| `done` | its turn ended: it walks home |
| `idle` | its session ended: it leaves after 2 minutes |

## The notes folder as a town

```ts
export type District = { id: string; name: string; note_count: number; mailbox: number; weeds: string[]; nested: string[]; notes: string[] };
export type Building = { id: string; district_id: string; title: string; slot: number; mtime: string; inbound: number; outbound: number; nested_count: number; stale: boolean };
/** The plot of each folder and each home; the server saves them so nothing moves. */
export type PlotMap = { sites: Record<string, number>; homes: Record<string, number> };
export type Vault = { name: string; districts: District[]; buildings: Building[]; plots?: PlotMap };
export type State = { boot_id: string; seq: number; vault: Vault; agents: Agent[] };
export type History = { events: HistoryEvent[]; initial_agents: Agent[]; truncated: boolean };
```

- A district is a top-level folder. `"."` is the root, shown as the town square.
- A building is a note that many other notes link to. `mailbox` counts files in the folder's `Inbox`. `weeds` are notes with no links, or old ones.
- Add optional fields for new features. Never rename or remove one.

## Routes

| Route | What it does |
|---|---|
| `POST /events` | Takes one `AgentEvent`. Answers 202, or 400 with a sentence |
| `GET /state` | The `State` now |
| `GET /history?since&until&limit` | The `History` for a replay |
| `GET /note?id=` | One note's details for the inspector. Never its text |
| `WS /ws` | Pushes each change to the page |

```ts
export type ServerBody =
  | { type: "snapshot"; vault: Vault; agents: Agent[] }
  | { type: "agent"; event_id: number; agent: Agent; plots?: PlotMap }
  | { type: "event"; event_id: number; agent: Agent; plots?: PlotMap }
  | { type: "touch"; note_id: string; building_id: string | null }
  | { type: "vault"; vault: Vault; agents: Agent[] };
export type ServerMessage = { boot_id: string; seq: number } & ServerBody;
```

`boot_id` changes when the server restarts, and `seq` counts up, so the page can tell when it missed something and ask for `/state` again.

Settings, all from the environment:

| Setting | Default | |
|---|---|---|
| `VAULT_PATH` | `mock-vault` | The notes folder to show |
| `DATA_DIR` | `data/<name>-<hash>` | Event log and plots. Refused if inside the notes folder |
| `PORT` | `8765` | Server port |
| `WEB_PORT` | `5173` | Page port; the only origin the server trusts |

There is no login on the local server: any program on the same computer can post events. That is why it listens on `127.0.0.1` only.

## The hook

One script, run by the AI tool on its hooks, reads the hook's JSON from standard input, asks `GET /state` for the agent's last event, and posts at most one event.

- `agent_id`: for a chat, the project folder's name plus the first 4 characters of the session id. For a helper, its type plus the first 8 characters of its own id, with `sender` set to its chat.
- `target`: the file's path if the tool names a file inside the notes folder; otherwise the agent's last target.
- It exits 0 always, prints nothing, and gives up after 3 seconds.

For Claude Code:

| Hook moment | Event |
|---|---|
| `UserPromptSubmit` | `thinking`, "Thinking about your message" |
| `SubagentStart` | `thinking`, "Starting" |
| `PreToolUse` with a file tool | `working`, "Reading", "Editing", "Writing" or "Searching" plus the file's name, or "outside the vault" |
| `PreToolUse`, other tools | `working`, a fixed phrase: "Running a command", "Searching the web", "Reading a web page", "Sending out a helper", or "Using" plus the tool's name |
| `PreToolUse` with a question to the user | `needs_approval`, "Has a question for you" |
| `PermissionRequest` | `needs_approval`, "Asks if it may use" plus the tool's name |
| `PostToolUse` | `working`, "Carrying on", only if it was waiting for that tool; otherwise nothing |
| `PostToolUseFailure` | "Carrying on" if it was waiting for that tool. Nothing if the user stopped it, if it still waits for the user about another tool, or if its helper is still out. Otherwise `working`, "A step failed" |
| `Stop` | `done`, "Finished, your turn" |
| `StopFailure` | `error`, "Stopped by an error" |
| `SubagentStop`, `SessionEnd` | `idle`, "Went home" |

In Claude Code's `settings.json`, the script is added under each of those hook names as an async command with a 10 second timeout and full paths. Other tools: map their own hook moments to the same events.
