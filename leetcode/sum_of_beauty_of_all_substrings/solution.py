class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def beauty_sum(self, s: str) -> int:
        n = len(s)
        total = 0
        for start in range(n):
            counts: dict[str, int] = {}
            # chars_with[c] is how many distinct chars occur exactly c times
            chars_with = [0] * (n + 1)
            highest = lowest = 0
            for end in range(start, n):
                count = counts.get(s[end], 0)
                counts[s[end]] = count + 1
                chars_with[count + 1] += 1
                if count == 0:
                    lowest = 1
                else:
                    chars_with[count] -= 1
                    if lowest == count and chars_with[count] == 0:
                        lowest = count + 1
                highest = max(highest, count + 1)
                total += highest - lowest
        return total
