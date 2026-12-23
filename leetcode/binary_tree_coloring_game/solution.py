from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h), h <= n <= 100 keeps the recursion shallow
    def btree_game_winning_move(self, root: TreeNode[int] | None, n: int, x: int) -> bool:
        # The best y is a neighbor of x: it claims that whole side of the tree
        largest_side = 0

        def size(node: TreeNode[int] | None) -> int:
            nonlocal largest_side
            if node is None:
                return 0
            left, right = size(node.left), size(node.right)
            if node.val == x:
                largest_side = max(left, right, n - left - right - 1)
            return left + right + 1

        size(root)
        return largest_side > n // 2
