---
name: test-quality-assurance
description: Test quality assurance workflow for LeetCode problems - verifies reproducibility, fixes linting issues, and ensures test structure matches JSON templates. Use ONLY when user explicitly requests test quality assurance or invokes this skill by name.
---

# Test Quality Assurance Rules

## CRITICAL: Follow These Steps EXACTLY - No Deviations

### 1. Problem Resolution

- Use active file context or user-provided problem name
- If unclear, run: `uv run python -m leetcode_py.tools.check_test_cases --threshold=10 --max=1`. When it lists none, ask the user

### 2. Test Reproducibility Verification Process

**MANDATORY 3-Step Process - Execute in Order:**

```bash
# Step 1: Regenerate from the JSON template. It never writes solution.py, and puts the
# other files back if it fails, so make no backup. Leave a {problem_name}_backup folder you find
uv run python scripts/problem_creation/batch.py regenerate {problem_name}

# Step 2: Verify linting pass (CRITICAL for CI)
bake lint

# Step 3: Verify tests pass (expected to fail if solution is incomplete)
bake p-test -p {problem_name}
# NOTE: in the batch-problem-creation flow the solution is implemented BEFORE this
# step, so tests MUST pass here. A failure = real defect: wrong expected values in
# the JSON test_cases (most common, see "Verified expected values" in problem-creation/SKILL.md) or a
# wrong solution. Debug it; do not dismiss it as "incomplete solution".
# SPIN GUARD: 12-20 tiny cases finish in well under a minute. If a pytest run
# exceeds ~1 min wall, it is an INFINITE LOOP in the solution or helper, not
# slowness — kill it (check `ps aux` for a pytest process burning ~100% CPU),
# run the parametrize cases one by one to find the spinner, fix the root cause.
# Never trust a truncated/backgrounded output file as a pass: an exit code
# observed on a run that ended early after logging only the first test is NOT
# a pass (hit with 1265 — a spinning pytest burned ~34 min and an early-truncated
# "exit 0" output masqueraded as green).
```

#### When only the README changes

After a JSON edit that only the README shows (description, examples, constraints, tags), run this in place of the 3 steps:

```bash
uv run python scripts/problem_creation/batch.py regenerate {problem_name}
oxfmt leetcode/{problem_name}/README.md
bake nb-to-py
git status --short leetcode/{problem_name}
```

Done when it lists `README.md` alone, or with a `playground.py` whose only change is `jupytext_version`: restore that one with `git restore`. Any other file means the JSON changed more than the README, so run the 3 steps. The commit hooks rebuild the docs page.

### 3. What NOT to Do

- **NEVER edit cookiecutter templates** (`{{cookiecutter.problem_name}}/` files)
- **NEVER run `bake p-gen -f` or `lcpy gen --force` on a solved problem** - they overwrite `solution.py` with a stub; use `batch.py regenerate`
- **NEVER modify helpers.py manually** - let regeneration handle it
- **NEVER skip ty verification** - this is the main CI issue
- **NEVER assume tests will pass** - they may fail if solution is incomplete
- **NEVER use `null` in JSON templates** - use `None` for Python None values

### 4. What to Do

- **ALWAYS use `batch.py regenerate {problem_name}`** (Step 1) for regeneration
- **ALWAYS verify ty passes** before considering task complete
- **ALWAYS check JSON template** if ty fails (look for `assert_assert_` bugs)
- **ALWAYS use `None` not `null` in JSON templates** for Python None values

## Test Case Standards

### Coverage Requirements

- **Count**: read "Test Cases Format" in `.agents/skills/problem-creation/SKILL.md` before you add or remove cases; it has the minimum
- **Edge cases**: Empty inputs, single elements, boundary values
- **Corner cases**: Maximum/minimum constraints, duplicates, sorted arrays
- **Normal cases**: Mixed scenarios with varied complexity

### JSON Format

- **CRITICAL**: Use `None` NOT `null` for Python None values in test cases
    - JSON templates use `None` directly: `"[1, None, 2]"` NOT `"[1, null, 2]"`
    - This ensures generated Python code passes linting (ruff/ty check for undefined name `null`)
- Use single quotes for Python strings: `'hello'` not `"hello"`
- Follow existing parametrize format
- Ensure valid Python list syntax in test_cases field

## Quick Commands

### CLI Commands (Recommended)

```bash
# Regenerate an existing problem, and keep its solution
uv run python scripts/problem_creation/batch.py regenerate {problem_name}

# Test specific problem
bake p-test -p {problem_name}

# Lint check
bake lint
```

### Development Commands

```bash
# Find problems needing enhancement
uv run python -m leetcode_py.tools.check_test_cases --threshold=10

# Check all problems (no limit)
uv run python -m leetcode_py.tools.check_test_cases --threshold=10 --max=none

# Check with custom threshold
uv run python -m leetcode_py.tools.check_test_cases --threshold=12
```

## Common Issues & Solutions

### Issue: \`assert_assert_missing_number\` Error

**Cause**: JSON template has `helpers_assert_name: "assert_missing_number"` but template adds `assert_` prefix
**Solution**: Change JSON to \`helpers_assert_name: "missing_number"\` so template generates \`assert_missing_number\`

### Issue: ty Import Errors

**Cause**: Regenerated helpers.py doesn't match test imports
**Solution**: Run Step 1 and verify JSON template is correct

### Issue: Tests Fail After Regeneration

**Expected**: Tests may fail if solution is incomplete (returns 0 or placeholder)
**Action**: This is normal - focus on ty passing, not test results
**Exception**: if the solution is already implemented (batch flow), failures are real
defects — fix the JSON test cases or the solution, then re-run the 3 steps

### Issue: pre-commit flags solution.py (B905 / E741 / RUF012 / N806 / ty list invariance)

**Cause**: the pre-commit hook runs `bake lint`, so both report the same errors.

- Fix: when a check reports one of these codes or a ty narrowing error, read "Solutions that pass the lint the first time" in `.agents/skills/problem-creation/SKILL.md`, which has the fix for each. Make it in `solution.py`, or in the JSON for a helper, never in another generated file
- Solution-defined doubly-linked `Node` classes (custom linked-list/design problems, e.g. 708 circular list, 716 MaxStack DLL) whose pointer fields are `Node | None` fail ty with one `unresolved-attribute`/`invalid-assignment` error per pointer access: ty cannot narrow attribute fields, and the dead-node marker `node.prev = None` assignment also fails (`invalid-assignment`). Fix at the solution level with self-linking non-Optional fields: `self.next: Node = next if next is not None else self` in `__init__`, dead marker `node.prev = node.next = node` plus `node.prev is not node` liveness checks (hit with 708/716, 12 errors at once). Recurs on linked-list/design problems in the unscrapable queue (919, 428, 431, 510, 369)
- Prevention (batch flow, where `bake lint` runs once at the end): every check that the batch prompt gives in place of `bake lint` is still required before you report PASS. They mirror what pre-commit's repo-wide run enforces, so a skipped one surfaces first at the batch's pre-commit and costs a fix and a full rerun (hit with 1849, whose agent skipped them and shipped a SIM110 `for`-loop-return). Run each through `uv run` from the repo root, because a bare `ruff check` does not use the repo's version

### Issue: \`null\` vs \`None\` in JSON Templates

**Cause**: JSON template uses \`null\` which causes linting errors in generated Python code

- Error: \`F821 Undefined name 'null'\` from ruff/ty
- Generated test files contain \`null\` which is not valid Python

**Solution**: Update JSON template to use \`None\` instead of \`null\`

- Change: \`"([1, null, 2], 3, 1)"\` → \`"([1, None, 2], 3, 1)"\`
- This applies to \`test_cases\` list and \`playground_setup\` fields
- After fixing JSON, regenerate with Step 1
- Generated code will now pass linting without manual edits

### Issue: hand-invented inputs pass value-range checks but violate STRUCTURAL constraints

**Cause**: verifying each entry against value ranges (\`grid[i][j]\` is 0 or 1, \`nums[i] <= 10^4\`) is not enough — shape invariants stated in the constraints must be checked too. Hit with 827 Making A Large Island: the statement guarantees an \`n x n\` (square) grid, but a test case like \`[[1], [1]]\` is 2x1; it passes all value checks and then crashes matrix-indexing solutions with \`IndexError\`, which reads as a solution bug rather than a test-data bug

- **Fix**: include shape invariants (\`grid.length == grid[i].length\`, row/col counts, ordering guarantees like "graph[i] is strictly increasing") in the reference-implementation verification script — assert the STRUCTURE of every input, not just element values
- Drop or reshape any case that violates a structural constraint, even if the expected output "looks right"

## Success Criteria

- **ty passes** with no errors (CRITICAL for CI)
- **Test structure matches JSON template** exactly
- **Original solution preserved** (user's code intact)
- **helpers.py generated correctly** (no `assert_assert_` bugs)
- **Reproducibility verified** (can regenerate consistently)

## When to Use This Workflow

- GitHub Actions CI failures due to ty errors
- Test reproducibility verification requests
- Need to ensure test structure matches JSON template
- CI test failures in reproducibility checks
