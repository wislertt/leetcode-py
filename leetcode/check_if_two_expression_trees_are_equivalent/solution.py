from collections import Counter

from leetcode_py import TreeNode


class Solution:
    # Time: O(n + m) for n and m nodes in the two trees
    # Space: O(n + m) for the stack; the counter holds at most 26 letters
    def check_equivalence(self, root1: TreeNode[str] | None, root2: TreeNode[str] | None) -> bool:
        # Addition is commutative and associative, so only the count of each letter matters
        balance: Counter[str] = Counter()
        for root, sign in ((root1, 1), (root2, -1)):
            stack = [root]
            while stack:
                node = stack.pop()
                if node is None:
                    continue
                if node.val != "+":
                    balance[node.val] += sign
                stack.extend([node.left, node.right])
        return not any(balance.values())
