from math import gcd, lcm


class Solution:
    # Time: O(n log v), v = max final value: n pushes and under n merges, each with a gcd
    # Space: O(n) for the stack, which is also the returned list
    def replace_non_coprimes(self, nums: list[int]) -> list[int]:
        stack: list[int] = []
        for num in nums:
            value = num
            while stack and gcd(stack[-1], value) > 1:
                value = lcm(stack.pop(), value)
            stack.append(value)
        return stack
