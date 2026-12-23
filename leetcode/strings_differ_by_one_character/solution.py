from collections import defaultdict


class Solution:
    # Time: O(n * m) expected, for n words of length m
    # Space: O(n * m) for the input words, O(n) extra
    def differ_by_one(self, dict: list[str]) -> bool:
        base = 131
        mod = (1 << 61) - 1
        hashes = [self._hash(word, base, mod) for word in dict]
        weight = 1
        for j in range(len(dict[0])):
            seen: defaultdict[int, list[str]] = defaultdict(list)
            for word, full in zip(dict, hashes, strict=True):
                key = (full - ord(word[j]) * weight) % mod
                for other in seen[key]:
                    if word[:j] == other[:j] and word[j + 1 :] == other[j + 1 :]:
                        return True
                seen[key].append(word)
            weight = weight * base % mod
        return False

    def _hash(self, word: str, base: int, mod: int) -> int:
        value = 0
        for char in reversed(word):
            value = (value * base + ord(char)) % mod
        return value
