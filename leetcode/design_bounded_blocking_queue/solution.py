from collections import deque
from threading import Condition, Lock


class BoundedBlockingQueue:
    # Time: O(1)
    # Space: O(capacity)
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.items: deque[int] = deque()
        self.lock = Lock()
        self.not_full = Condition(self.lock)
        self.not_empty = Condition(self.lock)

    # Time: O(1), excluding waiting
    # Space: O(1)
    def enqueue(self, element: int) -> None:
        with self.not_full:
            while len(self.items) == self.capacity:
                self.not_full.wait()
            self.items.append(element)
            self.not_empty.notify()

    # Time: O(1), excluding waiting
    # Space: O(1)
    def dequeue(self) -> int:
        with self.not_empty:
            while not self.items:
                self.not_empty.wait()
            element = self.items.popleft()
            self.not_full.notify()
            return element

    # Time: O(1)
    # Space: O(1)
    def size(self) -> int:
        with self.lock:
            return len(self.items)
