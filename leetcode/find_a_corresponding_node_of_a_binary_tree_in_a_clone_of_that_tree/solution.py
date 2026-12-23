from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h) where h = tree height
    def get_target_copy(
        self, original: TreeNode[int], cloned: TreeNode[int], target: TreeNode[int]
    ) -> TreeNode[int] | None:
        stack = [(original, cloned)]
        while stack:
            node, copy = stack.pop()
            if node is target:
                return copy
            if node.left is not None and copy.left is not None:
                stack.append((node.left, copy.left))
            if node.right is not None and copy.right is not None:
                stack.append((node.right, copy.right))
        return None
