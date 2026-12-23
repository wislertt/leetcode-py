import heapq


class Solution:
    # Time: O(n log n) for sorting and n heap pushes and pops; idle days are skipped
    # Space: O(n) for the sorted copy and the heap
    def max_events(self, events: list[list[int]]) -> int:
        ordered = sorted(events)
        ends: list[int] = []
        day = 0
        next_event = 0
        attended = 0
        while next_event < len(ordered) or ends:
            if not ends:
                day = ordered[next_event][0]
            while next_event < len(ordered) and ordered[next_event][0] <= day:
                heapq.heappush(ends, ordered[next_event][1])
                next_event += 1
            heapq.heappop(ends)
            attended += 1
            day += 1
            while ends and ends[0] < day:
                heapq.heappop(ends)
        return attended
