class Solution:
    # Time: O(n)
    # Space: O(n)
    def subarrays_with_more_zeros_than_ones(self, nums: list[int]) -> int:
        mod = 1_000_000_007
        seen = {0: 1}
        balance = smaller = total = 0
        for num in nums:
            # balance moves by one, so only one bucket joins or leaves the smaller set
            if num:
                smaller += seen.get(balance, 0)
                balance += 1
            else:
                balance -= 1
                smaller -= seen.get(balance, 0)
            seen[balance] = seen.get(balance, 0) + 1
            total = (total + smaller) % mod
        return total
