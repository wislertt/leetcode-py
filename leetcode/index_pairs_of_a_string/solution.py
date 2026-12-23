class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}
        self.is_end = False


class Solution:
    # n = len(text), m = longest word, w = total length of all words
    # Time: O(w + n * m)
    # Space: O(w), without the output
    def index_pairs(self, text: str, words: list[str]) -> list[list[int]]:
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                node = node.children.setdefault(char, TrieNode())
            node.is_end = True

        pairs: list[list[int]] = []
        for start in range(len(text)):
            node = root
            for end in range(start, len(text)):
                if text[end] not in node.children:
                    break
                node = node.children[text[end]]
                if node.is_end:
                    pairs.append([start, end])

        return pairs
