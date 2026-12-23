from leetcode_py import TreeNode


class Solution:
    # Time: O(n) for n nodes, each visited at most once
    # Space: O(n) for the stack
    def is_valid_sequence(self, root: TreeNode[int] | None, arr: list[int]) -> bool:
        stack = [(root, 0)]
        while stack:
            node, i = stack.pop()
            if node is None or i == len(arr) or node.val != arr[i]:
                continue
            if i == len(arr) - 1 and node.left is None and node.right is None:
                return True
            stack.extend([(node.right, i + 1), (node.left, i + 1)])
        return False
