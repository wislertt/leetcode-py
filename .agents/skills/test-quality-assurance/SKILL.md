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

**MANDATORY 6-Step Process - Execute in Order:**

```bash
# Step 1: Backup original files
cp -r leetcode/{problem_name} leetcode/{problem_name}_backup

# Step 2: Regenerate from JSON template (use bake, NOT uv run)
bake p-gen -p {problem_name} -f

# Step 3: Restore original solution ONLY
cp leetcode/{problem_name}_backup/solution.py leetcode/{problem_name}/solution.py

# Step 4: Verify linting pass (CRITICAL for CI)
bake lint

# Step 5: Verify tests pass (expected to fail if solution is incomplete)
bake p-test -p {problem_name}
# NOTE: in the batch-problem-creation flow the solution is implemented BEFORE this
# step, so tests MUST pass here. A failure = real defect: wrong expected values in
# the JSON test_cases (most common, see "Verified expected values" in problem-creation/SKILL.md) or a
# wrong solution. Debug it; do not dismiss it as "incomplete solution".
# A run over 1 minute is an infinite loop in the solution or a helper: the cases are
# tiny. Kill the pytest process, run the cases one by one to find the one that spins,
# and fix the cause. Output that stops after the first test is no pass, whatever its
# exit code.

# Step 6: Cleanup
rm -rf leetcode/{problem_name}_backup
```

### 3. What NOT to Do

- **NEVER edit cookiecutter templates** (`{{cookiecutter.problem_name}}/` files)
- **NEVER use `uv run python -m leetcode_py.cli.main gen`** - use `bake p-gen` instead
- **NEVER modify helpers.py manually** - let regeneration handle it
- **NEVER assume tests will pass** - they may fail if solution is incomplete

### 4. What to Do

- **ALWAYS use `bake p-gen -p {problem_name} -f`** for regeneration
- **ALWAYS verify ty passes** before considering task complete
- **ALWAYS restore original solution** after regeneration

## Test Case Standards

Read "Test Cases Format" and "Verified expected values" in `.agents/skills/problem-creation/SKILL.md` before you add, change or remove cases. They have the minimum count, what the cases cover, their format and how to compute each expected value.

## Quick Commands

### CLI Commands (Recommended)

```bash
# Generate enhanced problem
uv run lcpy gen -s {problem_name} -o leetcode --force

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

# Generate from JSON template (uses uv run lcpy internally)
bake p-gen -p {problem_name} -f
```

## Common Issues & Solutions

### Issue: `assert_assert_missing_number` Error

**Cause**: JSON template has `helpers_assert_name: "assert_missing_number"` but template adds `assert_` prefix
**Solution**: Change JSON to `helpers_assert_name: "missing_number"` so template generates `assert_missing_number`

### Issue: ty Import Errors

**Cause**: Regenerated helpers.py doesn't match test imports
**Solution**: Use `bake p-gen` (not uv run) and verify JSON template is correct

### Issue: Tests Fail After Regeneration

**Expected**: Tests may fail if solution is incomplete (returns 0 or placeholder)
**Action**: This is normal - focus on ty passing, not test results
**Exception**: if the solution is already implemented (batch flow), failures are real
defects — fix the JSON test cases or the solution, then run Step 6 and re-run the 6 steps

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
