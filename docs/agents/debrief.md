<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# Debrief

Every session that changes the repo writes one debrief before it reports its work done, and commits it with its work: an Implement, Automated review or review-fix run, a follow-up on a spec's branch, or a fix asked for in chat with no spec. A later retro reads it.

- Each line is `- **<Label>**: <fact>`: one fact about the repo, naming the file or path involved.
- Leave out labels with nothing to report, and write no file when nothing is left.
- Debriefs are committed, so they hold facts about the repo only, nothing personal from the session.
- End with one `- **Read**: <files>` line naming the pointed files the run opened, when it opened any.

Name the file by where the work lives (`<task>` is `implement`, `review`, `review-fix` or `follow-up`):

- **A ticket of a spec**: `.tracker/active/<slug>/debriefs/<YYYY-MM-DD>-<NN>-<task>.md`, `<NN>` the ticket's number.
- **A review or follow-up of the whole spec**: `.tracker/active/<slug>/debriefs/<YYYY-MM-DD>-<task>.md`; a later review the same day is `<YYYY-MM-DD>-review-<NN>.md`, from `02`, and its fix `<YYYY-MM-DD>-review-fix-<NN>.md`.
- **A later follow-up the same day**, of a ticket or the whole spec: the same name ending in `-follow-up-<NN>.md`, from `02`.
- **A task with no spec folder**: `.tracker/archive/<YYYY-MM-DD>-<slug>.md`.

The Automated review commits its review debrief before the review-fix run starts. `bake lint` refuses a review-fix debrief in a folder with no review debrief, and a `review-fix-<NN>` in a folder with no `review-<NN>`, whatever their dates.

## Labels

Each label names where the retro routes the fact.

- **Navigation**: an `AGENTS.md` pointer or a doc.
- **Automated checks**: the lint command, a hook or CI.
- **Coding standards**: `CODING_STANDARDS.md`.
- **Global AGENTS.md**: move a line out of `AGENTS.md`.
- **Tool economy**: a quieter command, or an oversized doc behind a pointer.
- **No-ops**: delete the line.
- **Information access**: access to logs or a service.
- **Stale steering**: fix the wrong or outdated line.
- **Human correction**: the label it reveals, from a maintainer's review comment or correction in chat. A reviewer agent's finding takes the label of its fix instead.
- **Repeated work**: a bake command, else a skill, else a doc behind a pointer. Report the steps the run did by hand; the retro spots the repeats across debriefs.
