# actionlint fails on every managed workflow

- **Automated checks**: actionlint 1.7.12 rejects the `$/.github/workflows/...` form and the `ubuntu-26.04` label that every managed workflow uses, so its exit code says nothing about a workflow change here.

Seen: 2026-12-23
