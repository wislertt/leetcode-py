from __future__ import annotations


class Node:
    def __init__(self, val: int = 0) -> None:
        self.val = val
        self.left: Node | None = None
        self.right: Node | None = None
        self.parent: Node | None = None


class Solution:
    # Time: O(h)
    # Space: O(1)
    def flip_binary_tree(self, root: Node, leaf: Node) -> Node:
        node, parent = leaf, leaf.parent
        while node is not root and parent is not None:
            grandparent = parent.parent
            if node.left is not None:
                node.right = node.left
            if parent.left is node:
                parent.left = None
            else:
                parent.right = None
            node.left = parent
            parent.parent = node
            node, parent = parent, grandparent
        leaf.parent = None
        return leaf
