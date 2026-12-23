class _Node:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _Node] = {}
        self.is_end = False


class Solution:
    # Time: O(n + s) for n words with s characters in total
    # Space: O(s) for the trie
    def longest_word(self, words: list[str]) -> str:
        root = _Node()
        for word in words:
            node = root
            for char in word:
                child = node.children.get(char)
                if child is None:
                    child = node.children[char] = _Node()
                node = child
            node.is_end = True

        best = ""
        for word in words:
            if len(word) < len(best) or (len(word) == len(best) and word >= best):
                continue
            node = root
            for char in word:
                node = node.children[char]
                if not node.is_end:
                    break
            else:
                best = word
        return best
