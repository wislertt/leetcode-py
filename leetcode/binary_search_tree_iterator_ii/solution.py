from leetcode_py import TreeNode


class BSTIterator:
    # In-order walk on demand: visited values are kept, so moving back is an index step.

    # Time: O(1)
    # Space: O(n) once every node has been visited
    def __init__(self, root: TreeNode[int] | None) -> None:
        self.node = root
        self.stack: list[TreeNode[int]] = []
        self.seen: list[int] = []
        self.index = -1

    # Time: O(1)
    # Space: O(1)
    def has_next(self) -> bool:
        return self.index + 1 < len(self.seen) or self.node is not None or bool(self.stack)

    # Time: O(1) amortized, as each node is pushed and popped once
    # Space: O(n)
    def next(self) -> int:
        self.index += 1
        if self.index == len(self.seen):
            while self.node is not None:
                self.stack.append(self.node)
                self.node = self.node.left
            node = self.stack.pop()
            self.seen.append(node.val)
            self.node = node.right
        return self.seen[self.index]

    # Time: O(1)
    # Space: O(1)
    def has_prev(self) -> bool:
        return self.index > 0

    # Time: O(1)
    # Space: O(1)
    def prev(self) -> int:
        self.index -= 1
        return self.seen[self.index]
