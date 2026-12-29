# Vault Town: shared world plan

Context file for the [setup prompt](setup-prompt.txt). It plans one shared world in which each member's town is its own island. The hub server is hosted by one person and is not built yet. A local town builds only the parts under "What a local town builds now".

## The three parts

| Part | Runs on | Holds |
|---|---|---|
| Local town | each member's computer | everything private: notes, paths, full events |
| Share client | inside the local town's server | nothing of its own; it sends the public island feed |
| Hub | the host's server | accounts, invitations, each island's public feed, the world map |

The local town never depends on the hub. If the hub is down, the town works as before and the share client tries again later, waiting longer each time.

## What leaves a member's computer

Only the public island feed, and only while "Share my island" is on.

| Sent | Detail |
|---|---|
| Island name | chosen by the member, at most 40 characters |
| Look | a small set of fixed choices (palette, roof style); no free text |
| Buildings | a count and each one's plot number. A label only if the member turns "Show folder names" on; otherwise "Building 1", "Building 2" |
| Homes | a count and each one's plot number |
| Villagers | a number local to the island, a kind (`chat` or `helper`), a provider, a status, and the plot it is at |
| Activity | one of a fixed list: `reading`, `writing`, `searching`, `command`, `web`, `helper`, `waiting`, `resting` |

Never sent: note titles, file names, paths, summaries, agent ids, project names, session ids, prompts, commands, the event log, or the member's notes.

## The feed (version 1)

Put these in `shared/share.ts`, beside one pure function `toPublic(state, settings): IslandSnapshot`. Everything that leaves the computer goes through it, and its tests prove nothing private passes.

```ts
export const SHARE_VERSION = 1;
export const ACTIVITIES = ["reading", "writing", "searching", "command", "web", "helper", "waiting", "resting"] as const;
export type Activity = (typeof ACTIVITIES)[number];

export type PublicVillager = {
  n: number;                      // 1, 2, 3 on this island; not the agent_id, and not stable across restarts
  kind: "chat" | "helper";
  provider: "anthropic" | "google" | "openai" | "custom";
  status: "idle" | "thinking" | "working" | "needs_approval" | "error" | "done";
  activity: Activity;
  at: { kind: "site" | "home" | "square"; plot: number };
};

export type IslandSnapshot = {
  v: typeof SHARE_VERSION;
  name: string;
  look: { palette: number; roofs: number };
  sites: { plot: number; label: string }[];
  homes: { plot: number }[];
  villagers: PublicVillager[];
};

/** Client to hub, over one WebSocket. */
export type ShareMessage =
  | { type: "hello"; v: typeof SHARE_VERSION; token: string }
  | { type: "snapshot"; island: IslandSnapshot }
  | { type: "villager"; villager: PublicVillager }    // one villager changed
  | { type: "gone"; n: number };                       // one villager left

/** Hub to client. */
export type HubMessage =
  | { type: "welcome"; island_id: string; slot: number }
  | { type: "refused"; reason: "bad_token" | "version" | "revoked" | "too_fast" | "too_big" };
```

Rules:

- The client sends `hello`, waits for `welcome`, sends one `snapshot`, then `villager` and `gone` as things change, and a fresh `snapshot` when buildings or homes change.
- At most 2 messages a second and 32 KB a message. The client batches to stay under both.
- A hub that does not know the version answers `refused` with `version`. The client then stops and tells the member.
- New fields may be added as optional. Anything else needs a new version number.

## Joining

- **Invite-only.** The host creates an invitation for one person. It is a single-use code that expires after 7 days.
- **Sign-in** on the hub's page is through an existing identity provider (for example GitHub), not passwords the hub stores itself. After sign-in the member enters the invitation code once. The host sees the list of members and can remove one at any time.
- **Town token.** A signed-in member creates a token for their town on the hub's page and pastes it into the local town's Settings. The local town keeps it in the data folder, never in the notes folder or the repository. The hub stores only a hash of it. The member or the host can revoke it.
- **Who sees what.** Only signed-in members see the world. There is no public page. Later options, each off until the host adds them: an island its owner hides from the world, and guest links that expire.

## The world

- A calm sea with one island for each member. The hub gives each island a slot on a spiral of hexagons around the centre and saves it. A slot never moves and is not reused while its member remains.
- From far away an island is drawn simply: its shape, roofs and a few lights, with its name. Coming close loads that island's snapshot and shows its villagers moving.
- A member's own island in the world is drawn from the public feed, the same as everyone sees it. Their private town stays the local page.
- Nothing in the world lets one member change another's island.

## The hub (the host builds this, not a local town)

- TypeScript on Bun: one server with HTTP, WebSocket and SQLite. It imports the same `shared/share.ts`.
- Behind HTTPS. It validates every message against the types above and drops anything else.
- It keeps each island's latest snapshot only. It keeps no history of villagers' activity.
- Limits for each token on rate, message size and villager count. A log of sign-ins, invitations and removals.
- Before friends join: a privacy note in plain words saying what is sent and kept, and a way for a member to delete their island and account.

## What a local town builds now

1. `shared/share.ts` with the types above and `toPublic`, with tests. Give it a state full of made-up private strings and prove none appears in the output.
2. The share client in the server: off by default, a no-op without a hub address and token, reconnecting with a growing wait.
3. Settings: "Share my island" (off), "Show folder names" (off), the hub address, the token, and a plain list of what is sent.
4. A stub hub used only in tests, to check the client end to end.

Not now: the hub itself, the world view, sign-in, invitations.
