class OrderedStream:
    # Time: O(n)
    # Space: O(n)
    def __init__(self, n: int) -> None:
        self.values: list[str | None] = [None] * n
        self.next_index = 0

    # Time: O(1) amortized over n calls, O(n) worst case for one call
    # Space: O(n) for the returned chunk
    def insert(self, id_key: int, value: str) -> list[str]:
        self.values[id_key - 1] = value
        chunk: list[str] = []
        while self.next_index < len(self.values):
            current = self.values[self.next_index]
            if current is None:
                break
            chunk.append(current)
            self.next_index += 1
        return chunk
