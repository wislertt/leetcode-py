class Solution:
    # Time: O(n)
    # Space: O(n)
    def longest_subsequence(self, arr: list[int], difference: int) -> int:
        longest_ending_at: dict[int, int] = {}

        for num in arr:
            longest_ending_at[num] = longest_ending_at.get(num - difference, 0) + 1

        return max(longest_ending_at.values())
