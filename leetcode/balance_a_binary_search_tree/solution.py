from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def balance_bst(self, root: TreeNode[int] | None) -> TreeNode[int] | None:
        nodes: list[TreeNode[int]] = []
        stack: list[TreeNode[int]] = []
        node = root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            nodes.append(node)
            node = node.right

        def build(low: int, high: int) -> TreeNode[int] | None:
            if low > high:
                return None
            mid = (low + high) // 2
            middle = nodes[mid]
            middle.left = build(low, mid - 1)
            middle.right = build(mid + 1, high)
            return middle

        return build(0, len(nodes) - 1)
