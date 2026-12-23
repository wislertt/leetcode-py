import heapq


class Solution:
    # Time: O(n + log(n * m) * log(n)) where n = len(target), m = max(target)
    # Space: O(n)
    def is_possible(self, target: list[int]) -> bool:
        total = sum(target)
        heap = [-value for value in target]
        heapq.heapify(heap)
        while -heap[0] > 1:
            largest = -heap[0]
            rest = total - largest
            if rest == 0 or rest >= largest:
                return False
            # undo every step on this index at once
            previous = largest % rest or rest
            if previous == largest:
                return False
            total = rest + previous
            heapq.heapreplace(heap, -previous)
        return True
