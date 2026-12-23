from collections import deque


class StreamChecker:
    # Aho-Corasick automaton
    # Time: O(L) where L is the total length of words
    # Space: O(L)
    def __init__(self, words: list[str]) -> None:
        self.children: list[dict[str, int]] = [{}]
        self.fail = [0]
        self.matches = [False]
        self.state = 0

        for word in words:
            node = 0
            for char in word:
                if char not in self.children[node]:
                    self.children[node][char] = len(self.children)
                    self.children.append({})
                    self.fail.append(0)
                    self.matches.append(False)
                node = self.children[node][char]
            self.matches[node] = True

        queue = deque(self.children[0].values())
        while queue:
            node = queue.popleft()
            for char, child in self.children[node].items():
                self.fail[child] = self._step(self.fail[node], char)
                self.matches[child] = self.matches[child] or self.matches[self.fail[child]]
                queue.append(child)

    def _step(self, node: int, char: str) -> int:
        while node and char not in self.children[node]:
            node = self.fail[node]
        return self.children[node].get(char, 0)

    # Time: O(1) amortized
    # Space: O(1)
    def query(self, letter: str) -> bool:
        self.state = self._step(self.state, letter)
        return self.matches[self.state]
