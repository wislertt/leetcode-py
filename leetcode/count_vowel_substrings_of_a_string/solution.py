class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_vowel_substrings(self, word: str) -> int:
        last_seen = dict.fromkeys("aeiou", -1)
        start = total = 0
        for end, char in enumerate(word):
            if char not in last_seen:
                start = end + 1
                continue
            last_seen[char] = end
            # Every start from the run's start to the oldest last vowel works
            total += max(0, min(last_seen.values()) - start + 1)
        return total
