class Solution:
    # Time: O(n * k) for n characters and k distinct letters (k <= 26)
    # Space: O(n) for the returned substrings, plus O(k) for the letter positions
    def max_num_of_substrings(self, s: str) -> list[str]:
        first: dict[str, int] = {}
        last: dict[str, int] = {}
        for i, c in enumerate(s):
            first.setdefault(c, i)
            last[c] = i

        result: list[str] = []
        prev_end = -1
        # Valid intervals are nested or disjoint, so an inner one replaces the outer one
        for start in first.values():
            end = last[s[start]]
            i = start
            while i <= end and first[s[i]] >= start:
                end = max(end, last[s[i]])
                i += 1
            if i <= end:
                continue
            if start <= prev_end:
                if end > prev_end:
                    continue
                result.pop()
            result.append(s[start : end + 1])
            prev_end = end
        return result
