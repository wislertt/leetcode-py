# A lambda in a loop reads a loop variable

- **Automated checks**: SonarCloud flags a function made in a loop that reads a loop variable (S1515), such as `min(found, key=lambda x: abs(x - preferred))` in `leetcode/closest_room/solution.py` (fixed in `2ca5c33b`). ruff `B023` is on and lets a `key=` lambda of `min`, `max` or `sorted` through, so only a new syntax-tree check would catch it.

Seen: 2026-12-23
