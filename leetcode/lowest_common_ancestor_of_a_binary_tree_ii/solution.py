from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h) for tree height h
    def lowest_common_ancestor(
        self, root: TreeNode[int], p: TreeNode[int], q: TreeNode[int]
    ) -> TreeNode[int] | None:
        targets = (p.val, q.val)
        # Iterative postorder, because a chain of 10^4 nodes exceeds the recursion limit
        stack: list[tuple[TreeNode[int] | None, bool]] = [(root, False)]
        found: list[int] = []  # targets found in each finished subtree

        while stack:
            node, expanded = stack.pop()
            if node is None:
                found.append(0)
            elif not expanded:
                stack.extend([(node, True), (node.right, False), (node.left, False)])
            else:
                count = found.pop() + found.pop() + (node.val in targets)
                if count == 2:
                    return node
                found.append(count)

        return None
