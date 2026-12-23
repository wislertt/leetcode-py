class Solution:
    # Time: O(n)
    # Space: O(1)
    def num_steps(self, s: str) -> int:
        steps = 0
        carry = 0
        for i in range(len(s) - 1, 0, -1):
            bit = int(s[i]) + carry
            if bit == 1:
                steps += 2
                carry = 1
            else:
                steps += 1
        return steps + carry
