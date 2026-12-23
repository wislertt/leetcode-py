import heapq


class DinnerPlates:
    # Time: O(1)
    # Space: O(n)
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.stacks: list[list[int]] = []
        self.open_indices: list[int] = []

    # Time: O(log n) amortized
    # Space: O(1)
    def push(self, val: int) -> None:
        # Trimmed stacks leave stale indices, and a stale minimum means that all are stale
        if self.open_indices and self.open_indices[0] >= len(self.stacks):
            self.open_indices.clear()
        if not self.open_indices:
            self.open_indices.append(len(self.stacks))
            self.stacks.append([])

        stack = self.stacks[self.open_indices[0]]
        stack.append(val)
        if len(stack) == self.capacity:
            heapq.heappop(self.open_indices)

    # Time: O(log n) amortized
    # Space: O(1)
    def pop(self) -> int:
        return self.pop_at_stack(len(self.stacks) - 1)

    # Time: O(log n) amortized
    # Space: O(1)
    def pop_at_stack(self, index: int) -> int:
        if not 0 <= index < len(self.stacks) or not self.stacks[index]:
            return -1

        stack = self.stacks[index]
        if len(stack) == self.capacity:
            heapq.heappush(self.open_indices, index)
        val = stack.pop()
        while self.stacks and not self.stacks[-1]:
            self.stacks.pop()
        return val
