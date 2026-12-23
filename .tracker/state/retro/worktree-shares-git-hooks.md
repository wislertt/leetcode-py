# Worktrees share one git hooks folder

- **Automated checks**: `bake setup-dev --fast` in a worktree installs the pre-commit hook into the main checkout's `.git/hooks`, which every worktree uses.

Seen: 2026-12-23
