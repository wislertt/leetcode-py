class Solution:
    # Time: O(n)
    # Space: O(1)
    def maximum_subsequence_count(self, text: str, pattern: str) -> int:
        first, second = pattern
        first_count = second_count = pairs = 0

        for char in text:
            if char == second:
                pairs += first_count
                second_count += 1
            if char == first:
                first_count += 1

        # Best insert: `first` at the front or `second` at the end.
        return pairs + max(first_count, second_count)
