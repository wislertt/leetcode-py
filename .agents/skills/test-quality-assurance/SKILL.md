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
# other files back if it fails, so make no backup. When it replaces uncommitted changes, it
# prints the folder that holds a copy. Leave a {problem_name}_backup folder you find
uv run python scripts/problem_creation/batch.py regenerate {problem_name}

# Step 2: Verify linting pass (CRITICAL for CI)
bake lint

# Step 3: Verify tests pass (expected to fail if solution is incomplete)
bake p-test -p {problem_name}
# NOTE: in the batch-problem-creation flow the solution is implemented BEFORE this
# step, so tests MUST pass here. A failure = real defect: wrong expected values in
# the JSON test_cases (most common, see "Verified expected values" in problem-creation/SKILL.md) or a
# wrong solution. Debug it; do not dismiss it as "incomplete solution".
# A run over 1 minute is an infinite loop in the solution or a helper: the cases are
# tiny. Kill the pytest process, run the cases one by one to find the one that spins,
# and fix the cause. Output that stops after the first test is no pass, whatever its
# exit code.
```

#### When only the README changes

After a JSON edit that only the README shows (description, examples, constraints, tags), run this in place of the 3 steps:

```bash
uv run python scripts/problem_creation/batch.py regenerate {problem_name}
oxfmt leetcode/{problem_name}/README.md
bake nb-to-py
git status --short leetcode/{problem_name}
```

Done when it lists `README.md` alone, or with a `playground.py` whose only change is `jupytext_version`: restore that one with `git restore`. Any other file no longer matched the JSON. Put back a hand edit by "README-only variant" in `.agents/skills/consistency-fix/SKILL.md`. For any other difference, run the 3 steps. The commit hooks rebuild the docs page.

### 3. What NOT to Do

- **NEVER edit cookiecutter templates** (`{{cookiecutter.problem_name}}/` files)
- **NEVER run `bake p-gen -f` or `lcpy gen --force` on a solved problem** - they overwrite `solution.py` with a stub; use `batch.py regenerate`
- **NEVER modify helpers.py manually** - let regeneration handle it
- **NEVER assume tests will pass** - they may fail if solution is incomplete

### 4. What to Do

- **ALWAYS use `batch.py regenerate {problem_name}`** (Step 1) for regeneration
- **ALWAYS verify ty passes** before considering task complete

## Test Case Standards

Read "Test Cases Format" and "Verified expected values" in `.agents/skills/problem-creation/SKILL.md` before you add, change or remove cases. They have the minimum count, what the cases cover, their format and how to compute each expected value.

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

### Issue: `assert_assert_missing_number` Error

**Cause**: JSON template has `helpers_assert_name: "assert_missing_number"` but template adds `assert_` prefix
**Solution**: Change JSON to `helpers_assert_name: "missing_number"` so template generates `assert_missing_number`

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
- For the ty errors of a `Node` class, read "Custom node classes" in `.agents/skills/problem-creation/special-types.md`

## Success Criteria

- **ty passes** with no errors (CRITICAL for CI)
- **Test structure matches JSON template** exactly
- **Original solution preserved** (user's code intact)
- **helpers.py generated correctly**
- **Reproducibility verified** (can regenerate consistently)

## When to Use This Workflow

- GitHub Actions CI failures due to ty errors
- Test reproducibility verification requests
- Need to ensure test structure matches JSON template
- CI test failures in reproducibility checks
