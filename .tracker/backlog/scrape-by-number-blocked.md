# `lcpy scrape -n` reports a blocked lookup as a missing problem

Status: needs-triage

`_get_slug_by_number` in `src/leetcode_py/tools/scraper.py` reads `https://leetcode.com/api/problems/algorithms/`. On 2026-12-22 that URL answered 403 with a Cloudflare page, so `lcpy scrape -n 205` printed `Problem number 205 not found`. Of the numbers tried, only 1 worked, through `COMMON_SLUGS`. `lcpy scrape -s <slug>` still worked.

`lcpy` is published, so its users hit this too.

- Find the slug from a source that answers, such as the GraphQL endpoint the slug route uses.
- Report a failed lookup as a failed lookup, not as a missing problem.
- Then simplify the manifest block of the batch-problem-creation skill, which takes slugs from doocs/leetcode to avoid this.
