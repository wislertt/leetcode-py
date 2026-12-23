from collections import Counter


class Solution:
    # Time: O(n * min_size)
    # Space: O(n * min_size)
    def max_freq(self, s: str, max_letters: int, min_size: int, max_size: int) -> int:
        # A longer substring never occurs more often than its min_size prefix.
        del max_size
        counts = Counter(s[i : i + min_size] for i in range(len(s) - min_size + 1))
        return max(
            (count for sub, count in counts.items() if len(set(sub)) <= max_letters),
            default=0,
        )
