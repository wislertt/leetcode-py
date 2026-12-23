# Cap the length of what `logged_test` logs

Status: needs-triage

`logged_test` in `src/leetcode_py/tools/logged_test.py` logs the full `repr` of every argument. `bake p-test` prints it, so near-limit cases gave up to 10.2 MB for one problem (1192). The problems from 1109 to 1224 avoid it with a second test method that has no `@logged_test`.

- Decide first: `logged_test` is part of the published package, so a cap changes what its users see and needs the maintainer's word.
- Done when a long argument is logged cut off, with its full length, and a short one as now.
- pytest also prints a long string argument as the test id. A cap here does not change that, so those cases still need `pytest.param(..., id="...")`.
