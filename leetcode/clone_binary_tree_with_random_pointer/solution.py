from __future__ import annotations


class Node:
    def __init__(
        self,
        val: int = 0,
        left: Node | None = None,
        right: Node | None = None,
        random: Node | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right
        self.random = random


class NodeCopy:
    def __init__(
        self,
        val: int = 0,
        left: NodeCopy | None = None,
        right: NodeCopy | None = None,
        random: NodeCopy | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right
        self.random = random


class Solution:
    # Time: O(n)
    # Space: O(n)
    def copy_random_binary_tree(self, root: Node | None) -> NodeCopy | None:
        if root is None:
            return None

        # Iterative walk over the child pointers, so a chain cannot exhaust the recursion limit
        copies: dict[Node, NodeCopy] = {}
        stack = [root]
        while stack:
            node = stack.pop()
            copies[node] = NodeCopy(node.val)
            stack.extend(child for child in (node.left, node.right) if child is not None)

        for node, copy in copies.items():
            copy.left = copies[node.left] if node.left else None
            copy.right = copies[node.right] if node.right else None
            copy.random = copies[node.random] if node.random else None

        return copies[root]
