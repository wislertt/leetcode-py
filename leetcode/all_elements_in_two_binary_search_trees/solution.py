import heapq
from collections.abc import Iterator

from leetcode_py import TreeNode


class Solution:
    # Time: O(n + m)
    # Space: O(n + m) for the output, plus O(h1 + h2) for the two stacks
    def get_all_elements(
        self, root1: TreeNode[int] | None, root2: TreeNode[int] | None
    ) -> list[int]:
        return list(heapq.merge(self._inorder(root1), self._inorder(root2)))

    def _inorder(self, root: TreeNode[int] | None) -> Iterator[int]:
        stack: list[TreeNode[int]] = []
        node = root
        while node is not None or stack:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.val
            node = node.right
