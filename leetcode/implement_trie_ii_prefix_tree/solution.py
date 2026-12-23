from typing import Any

from leetcode_py.data_structures import DictTree, RecursiveDict


class Trie(DictTree[str]):
    END_COUNT = "#"
    PASS_COUNT = "$"

    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        super().__init__()
        self.root: RecursiveDict[str] = {}

    # Time: O(m) where m is word length
    # Space: O(m)
    def insert(self, word: str) -> None:
        node: dict[str, Any] = self.root
        for char in word:
            node = node.setdefault(char, {})
            node[self.PASS_COUNT] = node.get(self.PASS_COUNT, 0) + 1
        node[self.END_COUNT] = node.get(self.END_COUNT, 0) + 1

    # Time: O(m) where m is word length
    # Space: O(1)
    def count_words_equal_to(self, word: str) -> int:
        node = self._find(word)
        return 0 if node is None else node.get(self.END_COUNT, 0)

    # Time: O(m) where m is prefix length
    # Space: O(1)
    def count_words_starting_with(self, prefix: str) -> int:
        node = self._find(prefix)
        return 0 if node is None else node[self.PASS_COUNT]

    # Time: O(m) where m is word length
    # Space: O(1)
    def erase(self, word: str) -> None:
        node: dict[str, Any] = self.root
        for char in word:
            child = node[char]
            child[self.PASS_COUNT] -= 1
            if child[self.PASS_COUNT] == 0:
                # No word uses this branch any more, so drop it whole
                del node[char]
                return
            node = child
        node[self.END_COUNT] -= 1

    # Time: O(m) where m is key length
    # Space: O(1)
    def _find(self, key: str) -> dict[str, Any] | None:
        node: dict[str, Any] = self.root
        for char in key:
            if char not in node:
                return None
            node = node[char]
        return node
