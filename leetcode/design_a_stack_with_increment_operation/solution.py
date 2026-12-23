class CustomStack:
    # Time: O(1)
    # Space: O(1)
    def __init__(self, max_size: int) -> None:
        self.max_size = max_size
        self.values: list[int] = []
        # pending[i] is an increment owed to values[0..i]
        self.pending: list[int] = []

    # Time: O(1) amortized
    # Space: O(n) for n stored elements, n <= max_size
    def push(self, x: int) -> None:
        if len(self.values) < self.max_size:
            self.values.append(x)
            self.pending.append(0)

    # Time: O(1) amortized
    # Space: O(1)
    def pop(self) -> int:
        if not self.values:
            return -1
        extra = self.pending.pop()
        if self.pending:
            self.pending[-1] += extra
        return self.values.pop() + extra

    # Time: O(1)
    # Space: O(1)
    def increment(self, k: int, val: int) -> None:
        if self.pending:
            self.pending[min(k, len(self.pending)) - 1] += val
