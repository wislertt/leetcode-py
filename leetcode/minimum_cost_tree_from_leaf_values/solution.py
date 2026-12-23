class Solution:
    # Time: O(n)
    # Space: O(n)
    def mct_from_leaf_values(self, arr: list[int]) -> int:
        total = 0
        stack: list[int] = []

        for value in arr:
            while stack and stack[-1] <= value:
                smaller = stack.pop()
                # Each leaf except the maximum pays once, against its smaller greater neighbour
                total += smaller * (min(stack[-1], value) if stack else value)
            stack.append(value)

        while len(stack) > 1:
            total += stack.pop() * stack[-1]

        return total
