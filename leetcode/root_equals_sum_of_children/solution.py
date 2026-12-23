from leetcode_py import TreeNode


class Solution:
    # Time: O(1)
    # Space: O(1)
    def check_tree(self, root: TreeNode[int] | None) -> bool:
        if root is None or root.left is None or root.right is None:
            return False
        return root.val == root.left.val + root.right.val
