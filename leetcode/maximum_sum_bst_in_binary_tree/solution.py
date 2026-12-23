from leetcode_py import TreeNode


class Solution:
    # Time: O(n)
    # Space: O(h) where h = tree height
    def max_sum_bst(self, root: TreeNode[int] | None) -> int:
        best = 0
        # (min key, max key, key sum) of each finished BST subtree; None marks a non-BST
        done: dict[int, tuple[int, int, int] | None] = {}
        stack = [(root, False)]
        while stack:
            node, children_done = stack.pop()
            if node is None:
                continue
            if not children_done:
                stack.append((node, True))
                stack.append((node.left, False))
                stack.append((node.right, False))
                continue
            low = high = node.val
            total = node.val
            is_bst = True
            if node.left is not None:
                left = done.pop(id(node.left))
                if left is None or left[1] >= node.val:
                    is_bst = False
                else:
                    low = left[0]
                    total += left[2]
            if node.right is not None:
                right = done.pop(id(node.right))
                if right is None or right[0] <= node.val:
                    is_bst = False
                else:
                    high = right[1]
                    total += right[2]
            done[id(node)] = (low, high, total) if is_bst else None
            if is_bst:
                best = max(best, total)
        return best
