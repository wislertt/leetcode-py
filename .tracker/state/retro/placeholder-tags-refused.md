# The description check refuses placeholder tags in backticks

- **Automated checks**: `scripts/check_descriptions.py` refuses `<pre>` and `<suf>` as statement placeholders even inside backticks (2117), so that description has `[pre]` and `[suf]`.

Seen: 2026-12-23
