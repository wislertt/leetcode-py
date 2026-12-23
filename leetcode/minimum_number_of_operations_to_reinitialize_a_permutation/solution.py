class Solution:
    # Time: O(n)
    # Space: O(1)
    def reinitialize_permutation(self, n: int) -> int:
        # The shuffle doubles indices mod n - 1, so the answer is the order of 2 mod n - 1.
        if n == 2:
            return 1
        steps = 1
        power = 2
        while power != 1:
            power = power * 2 % (n - 1)
            steps += 1
        return steps
