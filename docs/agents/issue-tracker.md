<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# Issue tracker: local markdown in `.tracker/`

Specs and tickets live as markdown files in `.tracker/`, committed to git.

## Local conventions

### Layout

- `.tracker/backlog/<slug>.md`: work not yet a spec, or moved out of one, with `Status: needs-triage`. A big item is a folder, `.tracker/backlog/<slug>/notes.md`, with its `research/` or `poc/` beside it.
- `.tracker/active/<slug>/`: one spec in progress, the slug matching the branch name where there is one. It holds `spec.md` (or `map.md` for `/wayfinder`), the tickets in `issues/`, and optionally `notes.md`, `research/`, `poc/` and `debriefs/`.
- `.tracker/archive/<slug>/`: a completed spec, the same shape as in `active/`, waiting for the retro that reads and deletes it. A single file in `archive/` holds the debrief of a small task with no spec folder.
- `.tracker/state/retro/<slug>.md`: a watch, a finding seen too few times to route or declined by the maintainer, kept by the Watch step of a retro. `state/` holds what a tracker step keeps between runs, not work.
- `.tracker/.scratch/` (gitignored): untracked working notes, such as for an effort whose work happens outside this repo. One-off research goes in the repo root's gitignored `.scratch/research/`.

Wherever a skill says `.scratch/`, it means `.tracker/active/`: a skill's `.scratch/<slug>/` is `.tracker/active/<slug>/`.

### Tickets and specs

- Tickets are one file per ticket at `.tracker/active/<slug>/issues/<NN>-<slug>.md`, numbered from `01`, never a single combined file
- State is a `Status:` line near the top of each ticket: a triage role (see `triage-labels.md`) while open, `resolved` when done
- Tick each acceptance box its evidence passed, then set `Status: resolved`
- Comments and history append under a `## Comments` heading
- An implement run appends its own line under its ticket's `## Comments`, even when its brief forbids other ticket edits
- Commit spec and ticket files on the branch implementation starts from, so workers see them. For multi-ticket features, use an integration branch: workers branch from it and merge back, status changes ride along with each merge, and the integration branch lands on `main` as one squash merge.
- A spec that must reach `main` before it finishes stays in `active/` on `main`
- A spec is completed when every ticket in its `issues/` is `resolved` or `wontfix` (every child ticket, for a `/wayfinder` map); a folder with no tickets yet stays active. The session that resolves a spec's last ticket moves its folder from `active/` to `archive/`, on the branch that resolves the ticket. A retro moves any completed spec still in `active/`.
- Research for a spec goes in `.tracker/active/<slug>/research/`
- When a ticket or the code departs from the spec, update the spec's Further Notes in the same run

### Promoting a backlog item

- **Big**: run `/grill-with-docs`, then `/to-spec`. The spec absorbs the seed; only what the spec still needs (research, a PoC, measurements) moves to `.tracker/active/<slug>/`, and the backlog item is deleted.
- **Small**: do it, then delete the item.

### When a skill says "publish to the issue tracker"

Create a file under `.tracker/active/<slug>/`, creating the directory if needed.

### When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user normally passes the path or the number.

### Wayfinding operations

Used by `/wayfinder`. The **map** is a file with one **child** file per ticket.

- **Map**: `.tracker/active/<effort>/map.md` (the Notes / Decisions-so-far / Fog body).
- **Child ticket**: `.tracker/active/<effort>/issues/NN-<slug>.md`, numbered from `01`, with the question in the body. A `Type:` line records the ticket type (`research`/`prototype`/`grilling`/`task`); a `Status:` line records `claimed`/`resolved`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `.tracker/active/<effort>/issues/` for files that are open, unblocked, and unclaimed; first by number wins.
- **Claim**: set `Status: claimed` and save before any work.
- **Resolve**: append the answer under an `## Answer` heading, set `Status: resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `map.md`. When every child is resolved, move the effort's folder to `.tracker/archive/`.
