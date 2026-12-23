class MRUQueue:
    # Fenwick tree over slots: a fetched value leaves its slot and takes the next free one.
    MAX_FETCHES = 2000

    # Time: O(n + q), q = MAX_FETCHES
    # Space: O(n + q)
    def __init__(self, n: int) -> None:
        self.size = n + self.MAX_FETCHES
        self.values = [0, *range(1, n + 1)]
        # tree[i] counts the occupied slots in (i - lowbit(i), i]
        self.tree = [max(0, min(i, n) - (i - (i & -i))) for i in range(self.size + 1)]

    # Time: O(log(n + q))
    # Space: O(1) amortized
    def fetch(self, k: int) -> int:
        slot = 0
        remaining = k
        step = 1 << (self.size.bit_length() - 1)
        while step:
            if slot + step <= self.size and self.tree[slot + step] < remaining:
                slot += step
                remaining -= self.tree[slot]
            step >>= 1
        slot += 1
        value = self.values[slot]
        self._add(slot, -1)
        self._add(len(self.values), 1)
        self.values.append(value)
        return value

    # Time: O(log(n + q))
    # Space: O(1)
    def _add(self, slot: int, delta: int) -> None:
        while slot <= self.size:
            self.tree[slot] += delta
            slot += slot & -slot
