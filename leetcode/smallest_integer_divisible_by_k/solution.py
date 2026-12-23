class Solution:
    # Time: O(k)
    # Space: O(1)
    def smallest_repunit_div_by_k(self, k: int) -> int:
        if k % 2 == 0 or k % 5 == 0:
            return -1

        # k is coprime to 10, so by pigeonhole a remainder of 0 appears within k steps
        remainder, length = 1 % k, 1
        while remainder != 0:
            remainder = (remainder * 10 + 1) % k
            length += 1
        return length
