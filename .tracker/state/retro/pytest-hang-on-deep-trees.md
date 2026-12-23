# pytest hangs on a recursion error in a deep tree

- **Repeated work**: a recursive solution that hits the recursion limit on a deep `TreeNode` makes pytest run for over 100 seconds with no result, because pytest compares the locals of the frames and `TreeNode.__eq__` walks the whole tree each time. `helpers.py` of `leetcode/insufficient_nodes_in_root_to_leaf_paths` turns the error into an `AssertionError`. A deep-tree case in another problem needs the same.

Seen: 2026-12-23
