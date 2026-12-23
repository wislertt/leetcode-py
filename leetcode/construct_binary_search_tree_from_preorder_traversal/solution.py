from leetcode_py import TreeNode


class Solution:
    # Preorder with an upper bound: a value joins the subtree while it is below the bound
    # Time: O(n) - each value is consumed once
    # Space: O(h) - recursion stack, h = tree height
    def bst_from_preorder(self, preorder: list[int]) -> TreeNode[int] | None:
        index = 0

        def build(bound: float) -> TreeNode[int] | None:
            nonlocal index
            if index == len(preorder) or preorder[index] >= bound:
                return None
            node = TreeNode(preorder[index])
            index += 1
            node.left = build(node.val)
            node.right = build(bound)
            return node

        return build(float("inf"))
