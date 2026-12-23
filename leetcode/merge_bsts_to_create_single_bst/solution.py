from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def can_merge(self, trees: list[TreeNode[int]]) -> TreeNode[int] | None:
        unmerged = {tree.val: tree for tree in trees}
        child_vals = {
            child.val for tree in trees for child in (tree.left, tree.right) if child is not None
        }
        tops = [tree for tree in trees if tree.val not in child_vals]
        if len(tops) != 1:
            return None

        root = tops[0]
        del unmerged[root.val]
        # Iterative walk, since the merged tree can be 50000 levels deep
        stack = [(root, 0, 10**9)]
        while stack:
            node, low, high = stack.pop()
            if not low < node.val < high:
                return None
            if node.left is None and node.right is None:
                subtree = unmerged.pop(node.val, None)
                if subtree is not None:
                    node.left, node.right = subtree.left, subtree.right
            if node.left is not None:
                stack.append((node.left, low, node.val))
            if node.right is not None:
                stack.append((node.right, node.val, high))

        return None if unmerged else root
