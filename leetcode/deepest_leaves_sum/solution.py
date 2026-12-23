from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(w), w = widest level
    def deepest_leaves_sum(self, root: TreeNode[int] | None) -> int:
        level = [root] if root is not None else []
        total = 0
        while level:
            total = sum(node.val for node in level)
            level = [child for node in level for child in (node.left, node.right) if child]
        return total
