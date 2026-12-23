# Drop the per-problem default in bakefile.py

Status: needs-triage

`MyBakebook.problem` in `bakefile.py` is the problem that `bake p-test`, `p-gen` and `p-del` take without `-p`. `register` in `scripts/problem_creation/batch.py` rewrites it for every batch, so two open problem pull requests conflict on that line. The docs now tell a contributor to keep the line out of the pull request.

Fix: make `-p` required, and remove the default and its rewrite in `register` (with the tests in `tests/repo/test_batch.py`). This changes `bake` commands users run, so the maintainer approves it first.

The problem count in `README.md` and two docs pages, and the catalog pages, are generated in each pull request and can conflict the same way.
