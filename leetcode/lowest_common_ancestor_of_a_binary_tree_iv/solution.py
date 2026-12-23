from leetcode_py import TreeNode


class Solution:
    # Time: O(n + m) for n tree nodes and m targets
    # Space: O(n + m)
    def lowest_common_ancestor(
        self, root: TreeNode[int], nodes: list[TreeNode[int]]
    ) -> TreeNode[int]:
        targets = {node.val for node in nodes}
        order = [root]
        for node in order:
            order.extend([child for child in (node.left, node.right) if child])

        # Children come before parents, so the first subtree holding every target is the answer
        found: dict[int, int] = {}
        for node in reversed(order):
            count = int(node.val in targets)
            for child in (node.left, node.right):
                if child:
                    count += found[child.val]
            if count == len(targets):
                return node
            found[node.val] = count
        return root
