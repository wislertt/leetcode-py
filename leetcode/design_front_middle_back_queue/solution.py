from collections import deque


class FrontMiddleBackQueue:
    # Two deques: left holds the first half, right the rest (same size or one more)

    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self.left: deque[int] = deque()
        self.right: deque[int] = deque()

    # Time: O(1)
    # Space: O(1)
    def push_front(self, val: int) -> None:
        self.left.appendleft(val)
        self._rebalance()

    # Time: O(1)
    # Space: O(1)
    def push_middle(self, val: int) -> None:
        if len(self.left) < len(self.right):
            self.left.append(val)
        else:
            self.right.appendleft(val)

    # Time: O(1)
    # Space: O(1)
    def push_back(self, val: int) -> None:
        self.right.append(val)
        self._rebalance()

    # Time: O(1)
    # Space: O(1)
    def pop_front(self) -> int:
        if not self.right:
            return -1
        val = self.left.popleft() if self.left else self.right.popleft()
        self._rebalance()
        return val

    # Time: O(1)
    # Space: O(1)
    def pop_middle(self) -> int:
        if not self.right:
            return -1
        if len(self.left) == len(self.right):
            return self.left.pop()
        return self.right.popleft()

    # Time: O(1)
    # Space: O(1)
    def pop_back(self) -> int:
        if not self.right:
            return -1
        val = self.right.pop()
        self._rebalance()
        return val

    # Time: O(1)
    # Space: O(1)
    def _rebalance(self) -> None:
        if len(self.left) > len(self.right):
            self.right.appendleft(self.left.pop())
        elif len(self.right) > len(self.left) + 1:
            self.left.append(self.right.popleft())
