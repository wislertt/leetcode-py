from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(w), where w is the widest level
    def max_level_sum(self, root: TreeNode[int] | None) -> int:
        if root is None:
            return 0

        best_level = 1
        best_sum = root.val
        level = 1
        nodes = [root]

        while nodes:
            level_sum = sum(node.val for node in nodes)
            if level_sum > best_sum:
                best_level, best_sum = level, level_sum
            nodes = [child for node in nodes for child in (node.left, node.right) if child]
            level += 1

        return best_level
