class Solution:
    # Time: O(n)
    # Space: O(n)
    def max_operations(self, nums: list[int], k: int) -> int:
        unmatched: dict[int, int] = {}
        operations = 0
        for num in nums:
            partner = k - num
            if unmatched.get(partner, 0) > 0:
                unmatched[partner] -= 1
                operations += 1
            else:
                unmatched[num] = unmatched.get(num, 0) + 1
        return operations
