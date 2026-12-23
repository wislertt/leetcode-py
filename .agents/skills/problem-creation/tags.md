# Tags

`_tags.list` in the JSON is the tag `next_problem.py` printed, or empty for `none`. Use a roadmap tag (`neetcode-150`, `blind-75`, `grind-75`, `algo-master-75`) only when the list of that roadmap in `scripts/problem_creation/problem_lists/` holds the problem number. A wrong tag spreads: `update_tags.py` reports it as missing, someone adds it to `tags.json5`, and the source list never had it.

`src/leetcode_py/cli/resources/leetcode/json/tags.json5` follows those source lists:

```bash
uv run python scripts/problem_creation/update_tags.py   # reports Missing and Removed per tag
uv run python scripts/problem_creation/insert_tag.py <tag_name> <problem_name>
uv run python scripts/problem_creation/update_tags.py   # again, until no Missing line is left
```

- Insert with the script, not by hand, because many tag blocks hold the same neighbouring entries.
- Give a tag with a hyphen its quotes, as in the file: `'"neetcode-150"'`.
- The script refuses a tag block it cannot find, and a name that sorts after every entry. Append that name by hand.
- The order is by full string: `partition_list` before `pascals_triangle`, `plus_one` before `populating_next...`. `bake lint` fails on an unsorted block and does not fix it.
- For a `Missing` or `Removed` line, follow `.agents/skills/update-tags/SKILL.md`.
