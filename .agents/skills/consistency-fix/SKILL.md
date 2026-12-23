---
name: consistency-fix
description: Use when `bake check-consistency` fails with README/file drift, when generated leetcode/ files diverge from JSON templates, when `bake p-gen -f` reports success but drift persists, or when generated files contain stub text (`TODO: Implement` / `O(?)`) despite solved solutions. Covers tag drift, oxfmt formatting drift, and clobber-window stub poisoning.
---

# Consistency Fix

Make the committed `leetcode/` files match what their JSON templates generate.

## How `bake check-consistency` works

It renames `leetcode/` to `.cache/check-consistency/backup`, generates every problem in its place, converts the notebooks, runs the lint without the docs generators and compares. Then it renames the real tree back and rebuilds the docs pages. It compares `README.md`, `__init__.py`, `helpers.py`, `test_solution.py` and `playground.py`, never `solution.py`.

In a diff, `-` is the committed file and `+` the generated one. **Make committed match generated.** When the committed content is the right one, put it in the JSON, because a hand edit that only the generated file holds is drift again on the next check.

**Interrupted-run recovery:** a killed run leaves `leetcode/` as stubs, with the real tree in `.cache/check-consistency/backup`. Restore it with `rm -rf leetcode && mv .cache/check-consistency/backup leetcode`. The next run refuses to start while that backup exists.

## Fix drift

```bash
bake check-consistency 2>&1 | grep -A25 "Drift:"
```

Read every hunk, because one file can hold several kinds of drift:

- **The Tags line**: it comes from the arrays in `tags.json5`, not from `_tags` in the problem's JSON.
- **Blank lines, indents, padding**: `oxfmt` formats each README in the lint. `bake p-gen` does not run it, so its "All checks passed" says nothing about this drift.
- **Content**: the JSON changed, or a generated file was edited by hand. Correct the JSON first if it is the wrong side.

The fix is the same for all of them:

```bash
uv run python scripts/problem_creation/batch.py regenerate {problem}   # once per problem
oxfmt "leetcode/{problem}/README.md"                                   # once per problem
bake nb-to-py                                                          # once, at the end
```

- `regenerate` keeps `solution.py`, where `bake p-gen -f` replaces it with a stub. When it replaces uncommitted changes, it names the folder that holds a copy.
- `oxfmt` alone misses drift inside a code fence, which it leaves as it is.
- `bake nb-to-py` turns the generated `playground.ipynb` into `playground.py`. When only `jupytext_version` changed there, restore the file with `git restore`: the check ignores that line.

## Stub content

**Symptom:** a docs page or a solution holds `# TODO: Implement <method>` and `# Time: O(?)`, often with a clean `git status`. Something generated files while `leetcode/` held stubs.

```bash
grep -rl "TODO: Implement" leetcode/*/solution.py docs/site/problems/
```

1. Restore each listed `solution.py`: by "Interrupted-run recovery" when that backup exists, otherwise with `git restore`.
2. Rebuild the docs pages from the real tree with `uv run python scripts/gen_problems.py`, which overwrites hand edits.

## Verify

Run `bake check-consistency` again. Only its `Consistency check PASSED` ends this work.
