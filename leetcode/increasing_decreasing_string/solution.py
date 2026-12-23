import string


class Solution:
    # Time: O(n * k), n = len(s), k = 26 letters; output join is O(n)
    # Space: O(n + k) for the output and the letter counts
    def sort_string(self, s: str) -> str:
        counts = dict.fromkeys(string.ascii_lowercase, 0)
        for ch in s:
            counts[ch] += 1

        result: list[str] = []
        order = string.ascii_lowercase
        while len(result) < len(s):
            for ch in order:
                if counts[ch]:
                    counts[ch] -= 1
                    result.append(ch)
            order = order[::-1]
        return "".join(result)
