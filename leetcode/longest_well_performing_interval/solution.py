class Solution:
    # Time: O(n)
    # Space: O(n)
    def longest_wpi(self, hours: list[int]) -> int:
        first_seen: dict[int, int] = {}
        score = 0
        longest = 0

        for i, hour in enumerate(hours):
            score += 1 if hour > 8 else -1

            if score > 0:
                longest = i + 1
                continue

            first_seen.setdefault(score, i)
            # The score moves by 1 per day, so score - 1 is reached before any lower score
            if score - 1 in first_seen:
                longest = max(longest, i - first_seen[score - 1])

        return longest
