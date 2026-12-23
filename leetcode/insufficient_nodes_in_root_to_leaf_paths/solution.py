from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h)
    def sufficient_subset(self, root: TreeNode[int] | None, limit: int) -> TreeNode[int] | None:
        if root is None:
            return None

        # Iterative post-order: depth can reach 5000, so avoid recursion limits.
        anchor = TreeNode(0, root)
        stack = [(root, anchor, limit, False)]
        while stack:
            node, parent, needed, processed = stack.pop()
            is_leaf = node.left is None and node.right is None
            if not is_leaf and not processed:
                stack.append((node, parent, needed, True))
                for child in (node.left, node.right):
                    if child is not None:
                        stack.append((child, node, needed - node.val, False))
                continue

            insufficient = is_leaf if processed else node.val < needed
            if insufficient and parent.left is node:
                parent.left = None
            elif insufficient:
                parent.right = None
        return anchor.left
