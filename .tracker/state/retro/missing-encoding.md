# Text files opened without an encoding pass the lint

- **Automated checks**: ruff `PLW1514` misses `read_text()` and `write_text()` on a variable, so a test can still fail on Windows only. `tests/tools/test_generator.py` has four such calls and a leftover `PLW1514` ignore in `pyproject.toml`. `PYTHONWARNDEFAULTENCODING=1` with `-W default::EncodingWarning` lists them all.

Seen: 2026-12-22
Seen: 2026-12-22
