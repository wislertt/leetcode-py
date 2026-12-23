import heapq


class Solution:
    # Time: O(n + k log n) for n classes and k extra students
    # Space: O(n)
    def max_average_ratio(self, classes: list[list[int]], extra_students: int) -> float:
        def gain(passed: int, total: int) -> float:
            return (total - passed) / (total * (total + 1))

        heap = [(-gain(passed, total), passed, total) for passed, total in classes]
        heapq.heapify(heap)
        for _ in range(extra_students):
            _, passed, total = heap[0]
            heapq.heapreplace(heap, (-gain(passed + 1, total + 1), passed + 1, total + 1))

        return sum(passed / total for _, passed, total in heap) / len(heap)
