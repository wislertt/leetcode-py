<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# Steering files

A Steering file directs an agent's work in this repo: `AGENTS.md`, which every context loads, and the files it points to.

## Maintenance rules

- Each meaning lives in one file; other files point to it.
- Write what the repo cannot show: the reason behind a choice, an unwritten convention, a gotcha. Configs, scripts and `--help` speak for themselves.
- State the behaviour you want; keep a prohibition for a hard guardrail.
- Whoever edits a Steering file prunes it. Cut a line that is stale, said elsewhere (keep the executable copy: config, code, a check), found by reading the repo, followed by default, too vague to change behaviour, or in conflict with another line. When a line still matters but not on every run, move it behind a pointer instead.
- Write an ADR only for a decision a reader still needs a year from now. Read the `/domain-modeling` three-part test strictly, and delete an ADR that fails it:
    - Hard to reverse means changing it costs users or other repos: a public name, a CLI flag's behaviour, a file format, or a file written into adopting repos. Internal code is never hard to reverse.
    - Surprising means a reader of the code would undo it without the reason.
    - When in doubt, write no ADR: put the reason in a one-line code comment or the module's README.
- An ADR holds the decision and its rejected options, in the glossary's terms. How the system works now goes in the docs.
- A change to a decision rewrites its ADR in place, as it stands now. Write no amendment section, no superseded or deprecated status, and no second ADR for a refinement, even where the skill's format offers one: an agent reads a superseded ADR as current.
- Fold a refinement into the ADR that owns its area, so each area has one ADR.
- When a decision is reversed, delete the old ADR. If the new decision passes the test, its Considered Options names the old approach and why it was dropped. Git keeps the history.
- Before deleting an ADR, move any reason only it holds to a code comment or the docs.
- An ADR for a decision not yet built names its ticket. Fold or rewrite it when the ticket lands.
- Never reuse an ADR number: a new one takes the next number after the highest in git history.
- bake writes the managed parts: edit only the editable blocks by hand. When a managed line is wrong, fix it in this order:
    1. Change it through the bakebook class in `bakefile.py`, when a setting or a seam covers it.
    2. Fix it in bakelib, by a patch or an issue.
    3. To fix it now, replace the template with a staged copy (`ManagedFile.from_text`) that changes only the wrong line, with a TODO comment that says what to fix in bakelib, and delete the copy when the release is out. Detach only a file that has diverged for good.
- Route each change through the Steering map below.

## Running a retro

A retro runs when the maintainer asks.

- **Last retro**: `retro-last.md`, in `.tracker/state/`, holds one line, `Last retro: <YYYY-MM-DD HH:MM> <UTC offset>`, and every step that works from the last retro reads it; a missing file means no retro yet. At Close, write this retro's time there and commit it with the Close commit. Beside it in `.tracker/state/`, `retro-fixes.md` holds one line per fix and `retro-scorecard.md` one row per retro.
- **Fix held**: first, mark each line of `retro-fixes.md` held or broken by its check, leaving the speed fixes to the Speed step; delete a held line. A broken one is a returning problem. Each approved fix gets a line: its number, the fix and how the next retro sees it held.
- **Archive**: move every completed spec folder from `.tracker/active/` to `.tracker/archive/`. A folder is completed when every ticket in its `issues/` has `Status: resolved` or `wontfix` (every child ticket for a `/wayfinder` map); a folder with no tickets yet stays active.
- **Read**: read `docs/agents/debrief.md` for the labels, then every debrief in `.tracker/archive/` (`archive/*/debriefs/` and the single debrief files), and the session log when one exists. For Claude Code, find the log with `command find ~/.claude/projects -maxdepth 2 -name '<session>*.jsonl'` (project folders start with `-`) and read it with `jq` or `grep`, never whole. List the spec folders and single debrief files in `.tracker/archive/` before reading.
- **Watch**: read every watch in `.tracker/state/retro/`, one `<slug>.md` file per finding a past retro did not route or the maintainer declined, with one `Seen: <YYYY-MM-DD>` line per sighting. Route a finding when it has 3 sightings dated within the last 30 days, counting its watch's `Seen:` lines and this retro's debriefs. Each debrief is one sighting, dated by the `<YYYY-MM-DD>` in its file name, unless a watch's `Seen:` line already counts it; a session-log finding is no sighting. A finding that gives wrong results or loses data is routed at once. A `Declined:` line in a watch overrides both rules. It means the maintainer turned down the proposed edit, so route that finding again only when the reason on the line no longer holds, even when it gives wrong results or loses data. At Close, drop `Seen:` lines older than 30 days and any `Missed:` line (in an old-form watch, its one `Seen:` is one sighting), and delete a watch left with no `Seen:` or `Declined:` line, or whose proposed edit the maintainer approved. Write each finding you did not route as a watch (a title, its label, the fact and its `Seen:` lines), adding to its watch when it has one.
- **Speed**: where the repo has a speed script, run it over the transcripts since the last retro, else count from the debriefs. Add to this retro's scorecard row: the sleep or poll share of worker time, full-suite runs and their failed share, hours of the same command with no edit, workers restarted per 10, refusals for the 3 guards with the most (where the repo has guards), the CI red share, the count of `Escaped` lines and of reverts on `main`. Compare shares and rates with the last row, never totals.
    - Check: mark each speed line in `retro-fixes.md` by its number. At target: held. Not moved at its second retro: revert its commit and tell the maintainer. `Escaped` or the CI red share rose after it: revert it now. Reverting a failed speed fix needs no question.
    - Pick: group the `Slow`, `Rework` and `In the way` lines by cause. Rank by hours from the script where there is one, then by sightings. Take at most 3. One loss of 30 minutes or more needs no three sightings.
    - Limits: the time limits under the `Slow` label in `docs/agents/debrief.md`, and one full lint before `main` (locally while CI has no minutes). Over a limit: move the slowest step to a later or rarer run, make it smaller, or remove it.
    - Fix, trying in this order: remove the step, run it less or later, make it smaller, add something. An added line or check names the line it replaces. Each fix is its own commit, its title naming the number it should move, outside the Close step's commit, so one can be found and reverted alone, and gets one `retro-fixes.md` line: its number, the value now, the target.
    - Gate: make no fix that lowers what is checked before `main` (a CI check, a review, a required test, a guard on data or secrets). Ask the maintainer, giving its runs, hours, failed share, the last thing it caught and what else would catch that. The maintainer decides, as for any change to this step or the script.
- **Route**: match each finding by its label to a row of the Steering map, or, when no row fits, to its home in "Which home for which content" below. Present the proposed edits for the maintainer's approval. Before editing a rule, read its git history: a rule added, removed and added again is settled by finding why it flips. Never add a second copy of a written rule: a returning problem needs a different fix (a reworded line, a lint step), and a script only when the pain is worth it. A wrong managed line follows the fix order in the Maintenance rules. A declined finding becomes an ADR only when it passes the three-part test.
- **Prune**: read the whole `AGENTS.md`, every Steering file an approved edit touches, the docs of the code the spec changed (the module's README and the `docs/reference/` pages that name it), and the glossary entries and ADRs the spec touched. Propose cuts by the Maintenance rules. Check each glossary entry and ADR against the code and apply the `/domain-modeling` rules. A doubtful line needs no proof. A pointed file that no `Read` line names across a whole spec has a badly worded pointer or is not needed. The maintainer approves each cut.
- **Report**: apply the approved edits and cuts, then report beside the findings:
    - The size in characters of each file with a size budget, such as `AGENTS.md` and `CODING_STANDARDS.md`, before and after the edits.
    - Every managed file `bakefile.py` replaces with a staged copy (`ManagedFile.from_text`) or detaches (`.detach()`).
- **Close**: read and route every debrief that landed since the retro first listed them, its own workers' included. When the retro keeps watches, update them as the Watch step says. For each finding whose proposed edit the maintainer declined, add a `Declined: <YYYY-MM-DD>, <reason>` line to its watch, and write the watch first when it has none. Then delete every debrief and spec read, whatever became of its findings; git keeps them. The retro ends when a new listing shows no debrief to read. When the maintainer asks for the commit, commit the archive moves, the deletions and the edits that need no commit of their own as one `chore(retro): …` that says what it consumed, names each cut and gives the sizes.

## Which home for which content

- What the project is and how to use it: root `README.md`.
- A step every contributor follows, a command to run: `CONTRIBUTING.md`.
- A procedure only a maintainer runs (a release, CI conventions): `docs/reference/`, linked from `CONTRIBUTING.md`.
- A judgement call about how to write code, comments or prose: `CODING_STANDARDS.md`.
- A rule with no exceptions: a lint step, or a test when it is a fact about the code.
- What a word of the project's domain means: the repo's glossary, or a module's. A tooling or workflow word: the Steering file that uses it.
- Why a decision was made: an ADR in `docs/adr/`.
- A doc for internal contributors, such as how the system works now: `docs/reference/`, or a module's README.
- A procedure only agents follow: `docs/agents/`.
- What an agent must know on every run: `AGENTS.md`, as a fact or a pointer.
- Work in progress (specs, tickets, research): the ticket tracker. It is temporary, so nothing outside it links into it: a doc that needs a finding from it states the finding itself.

## Steering map

Load: pushed (in every context), pointed (reached through a pointer), skill (loaded with a skill) or check (run by the lint command). Read by: the task that needs the file. Edit when: the debrief labels that route to it.

| File                                          | Load    | Read by                                     | Edit when                                    |
| --------------------------------------------- | ------- | ------------------------------------------- | -------------------------------------------- |
| `AGENTS.md`                                   | pushed  | Explore, Implement, Automated review, Retro | Navigation, Slow, In the way, Stale steering |
| `CODING_STANDARDS.md`                         | pointed | Implement, Automated review                 | Coding standards, Stale steering             |
| `docs/agents/pstack/comment-sicko.md`         | pointed | Automated review                            | Coding standards, Stale steering             |
| `docs/agents/pstack/unslop.md`                | pointed | Automated review                            | Coding standards, Stale steering             |
| `CONTRIBUTING.md`                             | pointed | Explore, Implement                          | Navigation, Stale steering                   |
| `docs/agents/steering.md`                     | pointed | Retro                                       | Stale steering                               |
| `docs/agents/debrief.md`                      | pointed | Implement, Automated review, Retro          | Stale steering                               |
| `docs/agents/domain.md`                       | pointed | Explore                                     | Navigation, Stale steering                   |
| `GLOSSARY-MAP.md` and the glossaries it lists | pointed | Explore, Implement                          | Navigation, Stale steering                   |
| `docs/adr/`                                   | pointed | Explore, Retro                              | Human correction, Stale steering             |
| `bake lint`                                   | check   | Implement, Automated review                 | Automated checks, Slow, Rework, Escaped      |
| `docs/agents/issue-tracker.md`                | pointed | Explore, Implement, Retro                   | Navigation, Stale steering                   |
| `docs/agents/triage-labels.md`                | pointed | Explore                                     | Stale steering                               |

| File                                                  | Load    | Read by   | Edit when                                           |
| ----------------------------------------------------- | ------- | --------- | --------------------------------------------------- |
| `README.md`                                           | pointed | Explore   | Navigation, Stale steering                          |
| `.agents/skills/*/SKILL.md` and the files beside them | skill   | Implement | Repeated work, Stale steering, Tool economy, No-ops |
| `.tracker/backlog/`                                   | pointed | Retro     | An experiment there has results                     |

An experiment is a backlog item with a `Hypothesis:` line. In a retro, the Read step also reads each one. When its `## Comments` hold the numbers of at least one full batch, the Route step proposes a verdict against its `Success:` line. A confirmed experiment changes the skill and any baseline the skill states. Close deletes an experiment with an approved verdict, and the commit message gives the verdict and its numbers. An experiment with no results stays.
