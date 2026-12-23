from itertools import islice


class Solution:
    # Time: O(n)
    # Space: O(1)
    def ways_to_make_fair(self, nums: list[int]) -> int:
        right = [sum(islice(nums, 0, None, 2)), sum(islice(nums, 1, None, 2))]
        left = [0, 0]
        count = 0
        for i, num in enumerate(nums):
            parity = i % 2
            right[parity] -= num
            # Removing index i swaps the parity of every later element.
            count += left[0] + right[1] == left[1] + right[0]
            left[parity] += num
        return count
