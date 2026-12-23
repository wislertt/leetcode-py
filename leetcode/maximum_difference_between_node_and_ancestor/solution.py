from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def max_ancestor_diff(self, root: TreeNode[int] | None) -> int:
        if root is None:
            return 0

        # An explicit stack, because a 5000-node chain exceeds Python's recursion limit.
        stack = [(root, root.val, root.val)]
        best = 0
        while stack:
            node, low, high = stack.pop()
            low = min(low, node.val)
            high = max(high, node.val)
            best = max(best, high - low)
            for child in (node.left, node.right):
                if child is not None:
                    stack.append((child, low, high))
        return best
