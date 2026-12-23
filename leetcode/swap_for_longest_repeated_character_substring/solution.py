from collections import Counter


class Solution:
    # Time: O(n) - each run of equal characters is scanned at most twice
    # Space: O(1) - at most 26 characters in the counter
    def max_rep_opt1(self, text: str) -> int:
        n = len(text)
        counts = Counter(text)
        best = 0
        start = 0

        while start < n:
            char = text[start]
            run_end = start
            while run_end < n and text[run_end] == char:
                run_end += 1

            # Swap a matching character into the gap, which joins the next run
            joined_end = run_end + 1
            while joined_end < n and text[joined_end] == char:
                joined_end += 1

            # The swapped-in character must exist, so the total count is the cap
            best = max(best, min(joined_end - start, counts[char]))
            start = run_end

        return best
