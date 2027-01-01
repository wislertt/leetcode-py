<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# Debrief

Every session that changes the repo writes one debrief before it reports its work done: an Implement, Automated review or review-fix run, a follow-up on a spec's branch, or a fix asked for in chat with no spec. It commits the debrief with its work; a run that may not commit leaves it uncommitted. A later retro reads it. A worker is the exception, below.

- Each line is `- **<Label>**: <fact>`: one fact about the repo, naming the file, path or command involved.
- Leave out labels with nothing to report, and write no file when nothing is left.
- A worker (a subagent a chat started) writes no debrief file: it ends its report with at most 3 lines in this format. The chat fixes each or copies it into its own debrief, and drops none silently.
- A COO session (a chat that runs workers) writes no review debrief. Its debrief also holds one `- **Set**: <n> tasks, <n> workers, <n> restarted at the context notice, <n> review rounds at most on one task` line, copied from the task notices. Its Slow lines name what no single worker sees: time with no worker running, several workers on one check, a brief too big, a question to the maintainer that a written rule answers.
- Debriefs are committed, so they hold facts about the repo only, nothing personal from the session.
- End with one `- **Read**: <files>` line naming the pointed files the run opened, when it opened any.

Name the file by where the work lives (`<task>` is `implement`, `review`, `review-fix` or `follow-up`):

- **A ticket of a spec**: `.tracker/active/<slug>/debriefs/<YYYY-MM-DD>-<NN>-<task>.md`, `<NN>` the ticket's number.
- **A review or follow-up of the whole spec**: `.tracker/active/<slug>/debriefs/<YYYY-MM-DD>-<task>.md`; a later review the same day is `<YYYY-MM-DD>-review-<NN>.md`, from `02`, and its fix `<YYYY-MM-DD>-review-fix-<NN>.md`.
- **A later follow-up the same day**, of a ticket or the whole spec: the same name ending in `-follow-up-<NN>.md`, from `02`.
- **A task with no spec folder**: `.tracker/archive/<YYYY-MM-DD>-<slug>.md`.

## Labels

Each label says what to report, or where the retro routes the fact.

- **Navigation**: an `AGENTS.md` pointer or a doc.
- **Automated checks**: the lint command, a hook or CI.
- **Coding standards**: `CODING_STANDARDS.md`.
- **Information access**: access to logs or a service.
- **Stale steering**: fix the wrong or outdated line.
- **Human correction**: the label it reveals, from a maintainer's review comment or correction in chat. A reviewer agent's finding takes the label of its fix instead.
- **Slow**: what held the run up, as a count or a time the command printed, with no guessed minutes: a command run again with no edit between (which one, how many times), a wait (a lock, CI, another agent, the maintainer), a restart, a check bigger than the change, or steps done by hand that one command could do. A command over its time limit is a Slow line, even when it does not feel slow: quick lint 3 s (10 s when worth it), one local test run about 2 minutes, no run over 10 minutes.
- **Rework**: work done twice, and the check or review that sent it back. A skill that fitted and was not used goes here, only when it led to this rework.
- **Escaped**: a defect this run met that was already on `main`: the commit or PR that brought it in, and how it was found.
- **In the way**: a rule, skill, guard or doc line that cost a step and changed nothing, or was wrong. Name it.
- **What went well**: a step or choice that worked and is worth keeping.
