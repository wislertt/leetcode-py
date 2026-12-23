from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def equal_to_descendants(self, root: TreeNode[int] | None) -> int:
        if root is None:
            return 0

        # Level order, so reversed order visits children before parents without recursion
        nodes = [root]
        for node in nodes:
            nodes.extend(child for child in (node.left, node.right) if child is not None)

        totals: dict[int, int] = {}
        count = 0
        for node in reversed(nodes):
            below = sum(totals[id(child)] for child in (node.left, node.right) if child is not None)
            if below == node.val:
                count += 1
            totals[id(node)] = node.val + below
        return count
