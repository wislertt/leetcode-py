<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# CODING_STANDARDS.md

Mechanical rules live in the automated checks (`bake lint --all-tiers`). This file holds the judgement calls.

## Python

- Name methods in snake_case.
- Write type hints in the built-in form: `list[str]`, `dict[str, int]`, `Type | None`.
- Follow the linters `bake lint` runs: ruff formats, sorts imports and lints, and ty checks types.
- Write no noise docstrings: a docstring that restates the function name adds nothing, such as `"""Test CLI help command."""` on `test_cli_help()`. Add one only for context the code does not convey.

## Problem folders

Each `leetcode/<problem_name>/` folder has:

- `README.md`: the problem description
- `solution.py`: the implementation, generated with a TODO placeholder
- `test_solution.py`: parametrized pytest tests
- `helpers.py`: the test helper functions
- `playground.py`: the interactive notebook. `bake p-gen` writes it as `playground.ipynb`, and the `nb-to-py` git hook converts it before the commit.
- `__init__.py`: an empty package file

To rebuild a solved problem after a JSON edit, run `uv run python scripts/problem_creation/batch.py regenerate <name>`: `bake p-gen --force` overwrites `solution.py` with a stub. Outside a batch, follow it with `bake nb-to-py`, then `pre-commit run --files leetcode/<name>/*` until it passes: its `bake lint` hook also rebuilds `docs/site/problems/<name>.mdx`, so commit that page too.

A review of new problems compares each solution with its own brute force on small random and boundary inputs, the Hard ones first, because one author wrote both the solution and its tests.

## Tests

- Log with loguru, so test output stays readable.
- Test every approach to a problem with the same cases. When a solution file has several classes (such as `Solution` and `SolutionMath`), parametrize the class, so all of them stay consistent:

```python
@pytest.mark.parametrize("solution_class", [Solution, SolutionMath])
@pytest.mark.parametrize("input_params, expected", test_cases)
def test_method(self, solution_class, input_params, expected):
    result = run_helper(solution_class, *input_params)
    assert_helper(result, expected)
```

## Comments

- A comment is one line, and only for a non-obvious why.
- A review checks every comment the diff adds against `docs/agents/pstack/comment-sicko.md` and reports each one that fails.
- A constraint comment says `do not remove`, `do not change wording`, or `talk to X before changing`. Keep it only when its rule is about something we cannot change. Otherwise offer the cheapest type, runtime check, test, or CI lint that enforces the rule, and wait for approval. If approved, encode the rule, then delete the comment. If not, delete the comment and report the constraint as open.
- `TODO`, `WAITING` and `SOMEDAY` comments stay. They override `comment-sicko.md`. Each names the work concisely in the form `MARKER(fields): text`, with any date as `YYYY-MM-DD`.
- `TODO` may name an owner, a date or both: `TODO(owner, 2027-03-01): text`.
- `WAITING` must name a revisit date and should link what it waits on: `WAITING(2027-03-01): drop the flag once https://github.com/org/repo/pull/123 ships`.
- `SOMEDAY` carries no commitment and may name an owner: `SOMEDAY(owner): text`.

## Prose

- One name per thing. One idea per sentence. Name the mechanism or the number.
- A review checks the prose the diff adds (docs, commit messages, PR bodies, tickets) against `docs/agents/pstack/unslop.md` and reports each line that fails.
