from leetcode_py import TreeNode


class FindElements:
    # Time: O(n)
    # Space: O(n)
    def __init__(self, root: TreeNode[int] | None) -> None:
        self.values: set[int] = set()
        stack: list[tuple[TreeNode[int] | None, int]] = [(root, 0)]
        while stack:
            node, value = stack.pop()
            if node is None:
                continue
            node.val = value
            self.values.add(value)
            stack.append((node.left, 2 * value + 1))
            stack.append((node.right, 2 * value + 2))

    # Time: O(1)
    # Space: O(1)
    def find(self, target: int) -> bool:
        return target in self.values
