from functools import cache


class Solution:
    # k is the longest digit run, so the pending length stays below 10^k
    # Time: O(n * m * 10^k * k)
    # Space: O(n * m * 10^k)
    def possibly_equals(self, s1: str, s2: str) -> bool:
        @cache
        def match(i: int, j: int, lead: int) -> bool:
            # lead > 0: s1 covers that many more unknown letters than s2; < 0: s2 does
            if i == len(s1) and j == len(s2):
                return lead == 0
            if lead <= 0 and i < len(s1) and s1[i].isdigit():
                length = 0
                for k in range(i, len(s1)):
                    if not s1[k].isdigit():
                        break
                    length = length * 10 + int(s1[k])
                    if match(k + 1, j, lead + length):
                        return True
                return False
            if lead >= 0 and j < len(s2) and s2[j].isdigit():
                length = 0
                for k in range(j, len(s2)):
                    if not s2[k].isdigit():
                        break
                    length = length * 10 + int(s2[k])
                    if match(i, k + 1, lead - length):
                        return True
                return False
            if lead > 0:
                return j < len(s2) and match(i, j + 1, lead - 1)
            if lead < 0:
                return i < len(s1) and match(i + 1, j, lead + 1)
            return i < len(s1) and j < len(s2) and s1[i] == s2[j] and match(i + 1, j + 1, 0)

        return match(0, 0, 0)
