class Solution:
    # Time: O(C * n), C = 26 window sizes, each one pass over s
    # Space: O(C) for the letter counts
    def equal_count_substrings(self, s: str, count: int) -> int:
        total = 0
        for letters in range(1, 27):
            size = letters * count
            if size > len(s):
                break
            seen: dict[str, int] = dict.fromkeys(s, 0)
            exact = 0
            for end, added in enumerate(s):
                seen[added] += 1
                if seen[added] == count:
                    exact += 1
                elif seen[added] == count + 1:
                    exact -= 1
                if end >= size:
                    removed = s[end - size]
                    seen[removed] -= 1
                    if seen[removed] == count:
                        exact += 1
                    elif seen[removed] == count - 1:
                        exact -= 1
                total += exact == letters
        return total
