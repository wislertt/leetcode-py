from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def max_product(self, root: TreeNode[int] | None) -> int:
        sums: list[int] = []
        parents: list[int] = []
        stack: list[tuple[TreeNode[int] | None, int]] = [(root, -1)]
        while stack:
            node, parent = stack.pop()
            if node is None:
                continue
            index = len(sums)
            sums.append(node.val)
            parents.append(parent)
            stack.append((node.left, index))
            stack.append((node.right, index))
        # Children come after their parents, so a reverse pass completes each subtree sum
        for index in range(len(sums) - 1, 0, -1):
            sums[parents[index]] += sums[index]
        total = sums[0]
        mod = 1_000_000_007
        return max(part * (total - part) for part in sums[1:]) % mod
