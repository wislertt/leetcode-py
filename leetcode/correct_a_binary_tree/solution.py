from collections import deque

from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def correct_binary_tree(self, root: TreeNode[int] | None) -> TreeNode[int] | None:
        # BFS each level right to left: only the invalid node points to a value already seen
        queue: deque[tuple[TreeNode[int] | None, TreeNode[int] | None]] = deque([(root, None)])
        seen: set[int] = set()
        while queue:
            node, parent = queue.popleft()
            if node is None:
                continue
            if node.right is not None and node.right.val in seen and parent is not None:
                if parent.left is node:
                    parent.left = None
                else:
                    parent.right = None
                break
            seen.add(node.val)
            queue.append((node.right, node))
            queue.append((node.left, node))
        return root
