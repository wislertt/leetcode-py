# Data structures

## Sub-features

- `TreeNode`, `ListNode` and `GraphNode` from `leetcode_py`, `DictTree` from `leetcode_py.data_structures`, and `DoublyListNode` from its `doubly_list_node` module.
- `print()` as text, and the diagram Jupyter shows.
- The text fallback when Graphviz is missing.

## How to get to it (user POV)

In a solution, a test or a notebook: `from leetcode_py import TreeNode`.

## Driving it with Python

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
cd "$RUN/practice"
cat >show.py <<'PY'
import sys

from leetcode_py import GraphNode, ListNode, TreeNode
from leetcode_py.data_structures import DictTree
from leetcode_py.data_structures.doubly_list_node import DoublyListNode

root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
assert root.to_list() == [3, 9, 20, None, None, 15, 7]
assert root.find_node(20).left.val == 15
cycle = ListNode.from_list([1, 2, 3])
cycle.next.next.next = cycle.next
graph = GraphNode.from_adjacency_list([[2, 4], [1, 3], [2, 4], [1, 3]])
assert GraphNode.to_adjacency_list(graph) == [[2, 4], [1, 3], [2, 4], [1, 3]]
trie = DictTree()
trie.root = {"a": {"b": {}}}
shapes = [root, ListNode.from_list([1, 2]), cycle, DoublyListNode.from_list([1, 2]), graph, trie]
want_svg = sys.argv[1] == "svg"
for shape in shapes:
    print(type(shape).__name__, shape, sep="\n")
    html = shape._repr_html_()
    assert ("<svg" in html) == want_svg, html
PY
python show.py svg
PATH=/nonexistent "$RUN/venv/bin/python" show.py text
```

Pass: exit 0. The tree prints as an indented tree with `└── 20`, the cycle ends in `... (cycle back to 2)`, and the second run prints the same text with no diagram.

## Gotchas

- When `dot` is a `mise` shim, it fails outside a folder that pins Graphviz. `env.sh` puts the real binary first.
