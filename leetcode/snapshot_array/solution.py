from bisect import bisect_right


class SnapshotArray:
    # Time: O(length)
    # Space: O(length + s), where s is the number of set calls
    def __init__(self, length: int) -> None:
        self.snap_count = 0
        self.snap_ids: list[list[int]] = [[0] for _ in range(length)]
        self.values: list[list[int]] = [[0] for _ in range(length)]

    # Time: O(1) amortized
    # Space: O(1)
    def set(self, index: int, val: int) -> None:
        if self.snap_ids[index][-1] == self.snap_count:
            self.values[index][-1] = val
        else:
            self.snap_ids[index].append(self.snap_count)
            self.values[index].append(val)

    # Time: O(1)
    # Space: O(1)
    def snap(self) -> int:
        self.snap_count += 1
        return self.snap_count - 1

    # Time: O(log s)
    # Space: O(1)
    def get(self, index: int, snap_id: int) -> int:
        position = bisect_right(self.snap_ids[index], snap_id) - 1
        return self.values[index][position]
