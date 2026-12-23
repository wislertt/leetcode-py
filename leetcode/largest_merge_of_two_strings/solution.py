import itertools


class Solution:
    # Suffix array of word1 + "#" + word2 by prefix doubling, then a greedy merge by suffix rank
    # Time: O((n + m) * log^2(n + m))
    # Space: O(n + m)
    def largest_merge(self, word1: str, word2: str) -> str:
        text = f"{word1}#{word2}"
        size = len(text)
        rank = [ord(char) for char in text]
        order = list(range(size))
        width = 1
        while True:
            keys = [(rank[i], rank[i + width] if i + width < size else -1) for i in range(size)]
            order.sort(key=keys.__getitem__)
            rank[order[0]] = 0
            for prev, cur in itertools.pairwise(order):
                rank[cur] = rank[prev] + (keys[prev] != keys[cur])
            if rank[order[-1]] == size - 1:
                break
            width *= 2

        merge: list[str] = []
        i, j, offset = 0, 0, len(word1) + 1
        while i < len(word1) and j < len(word2):
            if rank[i] > rank[offset + j]:
                merge.append(word1[i])
                i += 1
            else:
                merge.append(word2[j])
                j += 1
        merge.extend((word1[i:], word2[j:]))
        return "".join(merge)
