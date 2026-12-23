from leetcode_py import TreeNode


class Solution:
    # Time: O(n) for a string of length n: each character is pushed and popped at most once
    # Space: O(n) for the two stacks and the tree
    def exp_tree(self, s: str) -> TreeNode[str] | None:
        precedence = {"(": 0, "+": 1, "-": 1, "*": 2, "/": 2}
        operands: list[TreeNode[str]] = []
        operators: list[str] = []

        def combine() -> None:
            right = operands.pop()
            left = operands.pop()
            operands.append(TreeNode(operators.pop(), left, right))

        for char in s:
            if char.isdigit():
                operands.append(TreeNode(char))
            elif char == "(":
                operators.append(char)
            elif char == ")":
                while operators[-1] != "(":
                    combine()
                operators.pop()
            else:
                # Equal precedence combines first, which keeps - and / left-associative
                while operators and precedence[operators[-1]] >= precedence[char]:
                    combine()
                operators.append(char)

        while operators:
            combine()
        return operands[0]
