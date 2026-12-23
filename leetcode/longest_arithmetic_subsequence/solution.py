class Solution:
    # Time: O(n^2)
    # Space: O(n^2)
    def longest_arith_seq_length(self, nums: list[int]) -> int:
        # lengths[i][diff] = longest subsequence with that difference ending at index i
        lengths: list[dict[int, int]] = []
        longest = 0

        for i, num in enumerate(nums):
            ending_here: dict[int, int] = {}
            for j in range(i):
                diff = num - nums[j]
                ending_here[diff] = lengths[j].get(diff, 1) + 1
                longest = max(longest, ending_here[diff])
            lengths.append(ending_here)

        return longest
