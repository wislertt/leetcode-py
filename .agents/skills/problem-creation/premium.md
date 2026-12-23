# Premium problems

`lcpy scrape` fails on a premium problem with `Error: Problem N (slug) is premium: LeetCode gives no statement`. Fetch the statement from the web with `curl`:

- **First choice**: the doocs/leetcode mirror, which has every LeetCode problem. The URL follows from the number and the title: `https://raw.githubusercontent.com/doocs/leetcode/main/solution/0100-0199/0156.Binary%20Tree%20Upside%20Down/README_EN.md`. On a 404, list the folder: `curl -s https://api.github.com/repos/doocs/leetcode/contents/solution/0200-0299 | grep '"name"'`.
- **Fallback**: `https://leetcode.ca/all/{N}.html`, which has older wording and usually no constraints.

Then build the JSON by "Build from a web statement" in [`web-flow.md`](../batch-problem-creation/web-flow.md).
