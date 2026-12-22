# lcpy scrape

## Sub-features

- `-s <slug>` and `-n <number>`, each printing the problem as JSON.
- An unknown slug.

## How to get to it (user POV)

`lcpy scrape -s house-robber > house_robber.json`, the first step of adding a problem.

## Driving it with a shell

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
cd "$RUN/practice"
lcpy scrape -s house-robber >house_robber.json
python -c 'import json; p = json.load(open("house_robber.json")); print(p["number"], p["title"], p["difficulty"])'
if lcpy scrape -s no-such-problem-slug; then echo "accepted a bad slug" >&2; exit 1; fi
if lcpy scrape; then echo "accepted no option" >&2; exit 1; fi
```

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
lcpy scrape -n 198
```

Pass: the first block exits 0 and prints `198 House Robber Medium`. The second block prints the same problem.

## Gotchas

- Known defect: `lcpy scrape -n <number>` prints `Error: Problem number <number> not found` for nearly every number, since LeetCode answers its lookup with 403. Report the second block as failed until a fix lands, then drop this line.
- This drive calls leetcode.com, so run it once per sweep. When the lookup by slug fails too, LeetCode may be refusing the client: say so in the report, and retry once later.
- Slugs here use hyphens (`two-sum`), as on LeetCode. `lcpy gen -s` takes underscores (`two_sum`).
