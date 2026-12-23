from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def find_distance(self, root: TreeNode[int] | None, p: int, q: int) -> int:
        # Iterative, because a chain of 10^4 nodes exceeds the recursion limit
        parents: dict[int, int] = {}
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            for child in (node.left, node.right):
                if child:
                    parents[child.val] = node.val
                    stack.append(child)

        steps_from_p = {p: 0}
        node_val = p
        while node_val in parents:
            node_val = parents[node_val]
            steps_from_p[node_val] = len(steps_from_p)

        # Climb from q to the first ancestor of p, which is their lowest common ancestor
        node_val = q
        steps_from_q = 0
        while node_val not in steps_from_p:
            node_val = parents[node_val]
            steps_from_q += 1
        return steps_from_p[node_val] + steps_from_q
