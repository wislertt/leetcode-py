from collections import Counter


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def largest_vals_from_labels(
        self, values: list[int], labels: list[int], num_wanted: int, use_limit: int
    ) -> int:
        used: Counter[int] = Counter()
        total = 0
        for value, label in sorted(zip(values, labels, strict=True), reverse=True):
            if num_wanted == 0:
                break
            if used[label] < use_limit:
                used[label] += 1
                num_wanted -= 1
                total += value
        return total
