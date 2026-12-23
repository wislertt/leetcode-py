import heapq


class Solution:
    # Time: O((n + d) log n), d = max(days): the loop ends by day n + d
    # Space: O(n)
    def eaten_apples(self, apples: list[int], days: list[int]) -> int:
        batches: list[tuple[int, int]] = []  # min-heap of (rot day, apples left)
        day = eaten = 0
        while day < len(apples) or batches:
            if day < len(apples) and apples[day]:
                heapq.heappush(batches, (day + days[day], apples[day]))
            while batches and batches[0][0] <= day:
                heapq.heappop(batches)
            if batches:
                rot_day, count = heapq.heappop(batches)
                eaten += 1
                if count > 1:
                    heapq.heappush(batches, (rot_day, count - 1))
            day += 1
        return eaten
