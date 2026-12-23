from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def lca_deepest_leaves(self, root: TreeNode[int] | None) -> TreeNode[int] | None:
        if root is None:
            return None

        parents: dict[int, TreeNode[int]] = {}
        level: list[TreeNode[int]] = []
        next_level = [root]
        while next_level:
            level, next_level = next_level, []
            for node in level:
                for child in (node.left, node.right):
                    if child is not None:
                        parents[child.val] = node
                        next_level.append(child)

        ancestors = {node.val: node for node in level}
        while len(ancestors) > 1:
            ancestors = {parents[val].val: parents[val] for val in ancestors}
        return next(iter(ancestors.values()))
