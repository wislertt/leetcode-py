class CombinationIterator:
    # Time: O(k)
    # Space: O(k)
    def __init__(self, characters: str, combination_length: int) -> None:
        self.characters = characters
        self.indices = list(range(combination_length))
        self.exhausted = False

    # Time: O(k)
    # Space: O(k)
    def next(self) -> str:
        combination = "".join(self.characters[i] for i in self.indices)
        self._advance()
        return combination

    # Time: O(1)
    # Space: O(1)
    def has_next(self) -> bool:
        return not self.exhausted

    # Time: O(k)
    # Space: O(1)
    def _advance(self) -> None:
        size = len(self.indices)
        offset = len(self.characters) - size
        pivot = size - 1
        while pivot >= 0 and self.indices[pivot] == offset + pivot:
            pivot -= 1
        if pivot < 0:
            self.exhausted = True
            return
        self.indices[pivot] += 1
        for i in range(pivot + 1, size):
            self.indices[i] = self.indices[i - 1] + 1
