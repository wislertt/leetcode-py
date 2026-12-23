from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h)
    def sum_root_to_leaf(self, root: TreeNode[int] | None) -> int:
        total = 0
        # A stack, because a 1000-node chain would exceed the recursion limit
        stack: list[tuple[TreeNode[int] | None, int]] = [(root, 0)]
        while stack:
            node, prefix = stack.pop()
            if node is None:
                continue
            value = prefix << 1 | node.val
            if node.left is None and node.right is None:
                total += value
            stack.append((node.right, value))
            stack.append((node.left, value))
        return total
