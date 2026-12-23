from collections import deque


class MKAverage:
    # Two Fenwick trees over the values hold the counts and sums of the last m elements.
    MAX_VALUE = 100_000

    # Time: O(V) where V = 10^5 is the largest value
    # Space: O(V + m)
    def __init__(self, m: int, k: int) -> None:
        self.m = m
        self.k = k
        self.window: deque[int] = deque()
        self.counts = [0] * (self.MAX_VALUE + 1)
        self.sums = [0] * (self.MAX_VALUE + 1)

    # Time: O(log V)
    # Space: O(1) extra, the window holds at most m elements
    def add_element(self, num: int) -> None:
        self.window.append(num)
        self._update(num, 1)
        if len(self.window) > self.m:
            self._update(self.window.popleft(), -1)

    # Time: O(log V)
    # Space: O(1)
    def calculate_mk_average(self) -> int:
        if len(self.window) < self.m:
            return -1
        total = self._sum_smallest(self.m - self.k) - self._sum_smallest(self.k)
        return total // (self.m - 2 * self.k)

    def _update(self, value: int, sign: int) -> None:
        index = value
        while index <= self.MAX_VALUE:
            self.counts[index] += sign
            self.sums[index] += sign * value
            index += index & -index

    def _sum_smallest(self, size: int) -> int:
        position = total = 0
        step = 1 << (self.MAX_VALUE.bit_length() - 1)
        while step:
            nxt = position + step
            if nxt <= self.MAX_VALUE and self.counts[nxt] < size:
                position = nxt
                size -= self.counts[nxt]
                total += self.sums[nxt]
            step >>= 1
        # The remaining elements all equal the next value.
        return total + size * (position + 1)
