# Special problem types

Rules for the problem types that need more than a plain function. Read the section of your type.

## Trees

- `solution_imports` and `test_imports` import `TreeNode`: `from leetcode_py import TreeNode`. A nullable parameter is `TreeNode | None`.
- Build the input in the run helper with `TreeNode.from_list(root_list)`.
- Write test arrays in LeetCode's compact form. `from_list` gives a `None` entry no child slots, so padding under a null parent (the entries after `[3, None, 2, None, 1]`) is dropped without a warning.
- Take each `expected_list` from the tree `from_list` builds, not from the array you typed. When in doubt, run `TreeNode[int].from_list(...)` and print the structure.
- For "reconstruct from two traversals" problems (105, 106, 889), generate the input pairs from random trees, because a pair written by hand is often no valid traversal of any tree. The reference first asserts that its result traverses back to the inputs.
- When several trees are valid answers (889), set expected to `[preorder_list, postorder_list]` and let the assert helper traverse the returned tree, because equality with one tree fails valid solutions.
- For exponential lists of trees (894), compare sorted `to_list()` results for small `n`, with a sort key that accepts `None` such as `(len, str)`, and only the count for large `n`.

## Linked lists

- `solution_imports` and `test_imports` import `ListNode`: `from leetcode_py import ListNode`. A nullable parameter is `ListNode | None`.
- Build the input in the run helper with `ListNode.from_list(head_list)`.
- `to_list()` and `==` stop at 1000 nodes: for longer lists compare `to_list(max_length=...)` in the helper.

## Custom node classes

A `Node` class in `solution_contents` whose `__init__` annotations name the class itself fails `bake p-gen` with F821. Set `solution_imports` to `from __future__ import annotations`.

In a circular or doubly-linked list (708, 716), a pointer typed `Node | None` fails ty at each access, because ty does not narrow attributes. Type it `Node` and link a node to itself in place of `None`:

- in `__init__`: `self.next: Node = next if next is not None else self`
- to mark a removed node: `node.prev = node.next = node`, checked with `node.prev is not node`

## Design problems

- Set `solution_class_name` to the custom class (`LRUCache`) and list every method, `__init__` included. Model the JSON on `lru_cache.json`.
- `test_imports` imports only the class in `solution_class_name`.
- In `helpers_run_body`, write `codec = None`, not `codec: Codec | None = None`. `helpers.py` never imports the solution class, so the annotation fails with F821.
- `bake p-gen` removes a `solution_imports` line that the stub does not use yet. That is expected: the finished `solution.py` has its own imports, and `bake check-consistency` does not compare it.
- Operation sequences follow the rules of the statement as well as its value limits: no move after a win, players in turn, as many inputs as operations. Build the sequences with a small helper, and let the reference assert those rules as it computes the outputs.

## Interactive problems

For a statement that gives a helper API over hidden data (`knows(a, b)` in 277):

- The test case is the hidden data and the expected answer.
- Model the API as a method that reads a class attribute: `graph: ClassVar[list[list[int]]] = []` in `solution_class_content`, with `from typing import ClassVar` in `solution_imports`.
- `helpers_run_body` sets the data first: `implementation.graph = graph`, then `return implementation.find_celebrity(len(graph))`.

## Tries and other dict-based trees

- `solution_imports`: `from leetcode_py.data_structures import DictTree, RecursiveDict`.
- Inherit from `DictTree[str]`, which also draws the tree. Model the JSON on `implement_trie_prefix_tree.json`.
- Type the nested nodes as `dict[str, Any]`, with `from typing import Any`, when `RecursiveDict[str]` does not fit, as in `design_add_and_search_words_data_structure`.

## Several solution classes

When the user asks for more than one approach, "Tests" in `CODING_STANDARDS.md` wants the same cases run on every class. Set that in the JSON, because `test_solution.py` is generated from it:

- `decorator` of the test method: `@pytest.mark.parametrize("solution_class", [Solution, SolutionDFS])`, with every class in the list.
- Its `signature` starts with `(self, solution_class: type, ...`, and its `body` passes `solution_class` to the run helper in place of `Solution`.
- `test_imports` imports every class.
- `solution_contents` holds a stub of each class after the first, so the tests can import it before the solution is written.
