from collections import deque
from itertools import accumulate, pairwise


class Solution:
    # Time: O(n)
    # Space: O(n)
    def box_delivering(
        self, boxes: list[list[int]], ports_count: int, max_boxes: int, max_weight: int
    ) -> int:
        del ports_count  # the answer depends only on whether neighboring ports differ
        weights = list(accumulate((weight for _, weight in boxes), initial=0))
        changes = list(accumulate((int(a[0] != b[0]) for a, b in pairwise(boxes)), initial=0))
        trips = [0] * (len(boxes) + 1)
        # Load starts with increasing trips[start] - changes[start]
        starts: deque[int] = deque()
        for end in range(1, len(boxes) + 1):
            new = end - 1
            while starts and trips[starts[-1]] - changes[starts[-1]] >= trips[new] - changes[new]:
                starts.pop()
            starts.append(new)
            while starts[0] < end - max_boxes or weights[end] - weights[starts[0]] > max_weight:
                starts.popleft()
            trips[end] = trips[starts[0]] - changes[starts[0]] + changes[end - 1] + 2
        return trips[-1]
