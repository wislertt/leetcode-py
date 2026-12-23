from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h)
    def sufficient_subset(self, root: TreeNode[int] | None, limit: int) -> TreeNode[int] | None:
        if root is None:
            return None

        remaining = limit - root.val
        if root.left is None and root.right is None:
            return root if remaining <= 0 else None

        root.left = self.sufficient_subset(root.left, remaining)
        root.right = self.sufficient_subset(root.right, remaining)
        return root if root.left or root.right else None
