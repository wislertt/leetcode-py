from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h), where h is the height of the tree
    def sum_even_grandparent(self, root: TreeNode[int] | None) -> int:
        total = 0
        # Each entry: node, whether its parent is even, whether its grandparent is even
        stack = [(root, False, False)]
        while stack:
            node, parent_even, grandparent_even = stack.pop()
            if node is None:
                continue
            if grandparent_even:
                total += node.val
            even = node.val % 2 == 0
            stack.append((node.left, even, parent_even))
            stack.append((node.right, even, parent_even))
        return total
