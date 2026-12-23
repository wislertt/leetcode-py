from collections import Counter


class Encrypter:
    # k = len(keys), d = total characters in dictionary
    # Time: O(k + d)
    # Space: O(k + d)
    def __init__(self, keys: list[str], values: list[str], dictionary: list[str]) -> None:
        self.table = dict(zip(keys, values, strict=True))
        self.counts = Counter(self.encrypt(word) for word in dictionary)

    # n = len(word1)
    # Time: O(n)
    # Space: O(n)
    def encrypt(self, word1: str) -> str:
        if not all(char in self.table for char in word1):
            return ""
        return "".join([self.table[char] for char in word1])

    # m = len(word2)
    # Time: O(m)
    # Space: O(1)
    def decrypt(self, word2: str) -> int:
        return self.counts[word2]
