from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def find_nearest_right_node(
        self, root: TreeNode[int], u: TreeNode[int]
    ) -> TreeNode[int] | None:
        level = [root]
        while level:
            next_level: list[TreeNode[int]] = []
            for i, node in enumerate(level):
                if node is u:
                    return level[i + 1] if i + 1 < len(level) else None
                next_level.extend([c for c in (node.left, node.right) if c is not None])
            level = next_level
        return None
