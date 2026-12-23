import random


class _Node:
    __slots__ = ("next", "val")

    def __init__(self, val: int, height: int) -> None:
        self.val = val
        self.next: list[_Node | None] = [None] * height


class Skiplist:
    # Space: O(n) expected, two links per node on average
    MAX_HEIGHT = 16

    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self._head = _Node(-1, self.MAX_HEIGHT)

    # Time: O(log n) expected
    # Space: O(1)
    def _predecessors(self, num: int) -> list[_Node]:
        """Return, for each level, the last node whose value is below num."""
        result = [self._head] * self.MAX_HEIGHT
        node = self._head
        for level in range(self.MAX_HEIGHT - 1, -1, -1):
            while (following := node.next[level]) is not None and following.val < num:
                node = following
            result[level] = node
        return result

    # Time: O(log n) expected
    # Space: O(1)
    def search(self, target: int) -> bool:
        node = self._predecessors(target)[0].next[0]
        return node is not None and node.val == target

    # Time: O(log n) expected
    # Space: O(1) expected for the new node
    def add(self, num: int) -> None:
        height = 1
        while height < self.MAX_HEIGHT and random.random() < 0.5:
            height += 1
        node = _Node(num, height)
        for level, previous in enumerate(self._predecessors(num)[:height]):
            node.next[level] = previous.next[level]
            previous.next[level] = node

    # Time: O(log n) expected
    # Space: O(1)
    def erase(self, num: int) -> bool:
        predecessors = self._predecessors(num)
        node = predecessors[0].next[0]
        if node is None or node.val != num:
            return False
        for level, following in enumerate(node.next):
            predecessors[level].next[level] = following
        return True
