from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def get_lonely_nodes(self, root: TreeNode[int] | None) -> list[int]:
        lonely: list[int] = []
        stack = [root] if root is not None else []
        while stack:
            node = stack.pop()
            children = [child for child in (node.left, node.right) if child is not None]
            if len(children) == 1:
                lonely.append(children[0].val)
            stack.extend(children)
        return lonely
