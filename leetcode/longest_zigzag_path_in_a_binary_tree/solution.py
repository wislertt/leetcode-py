from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h)
    def longest_zig_zag(self, root: TreeNode[int] | None) -> int:
        best = 0
        # Each entry: node, path length if the next step is left, and if it is right
        stack = [(root, 0, 0)]
        while stack:
            node, go_left, go_right = stack.pop()
            if node is None:
                continue
            best = max(best, go_left, go_right)
            stack.append((node.left, 0, go_left + 1))
            stack.append((node.right, go_right + 1, 0))
        return best
