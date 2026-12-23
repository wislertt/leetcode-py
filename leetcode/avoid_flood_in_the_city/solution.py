import heapq


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def avoid_flood(self, rains: list[int]) -> list[int]:
        next_rain = [-1] * len(rains)
        later: dict[int, int] = {}
        for day in range(len(rains) - 1, -1, -1):
            lake = rains[day]
            if lake:
                next_rain[day] = later.get(lake, -1)
                later[lake] = day

        full: set[int] = set()
        due: list[tuple[int, int]] = []
        ans: list[int] = []
        for day, lake in enumerate(rains):
            if lake:
                if lake in full:
                    return []
                full.add(lake)
                if next_rain[day] != -1:
                    heapq.heappush(due, (next_rain[day], lake))
                ans.append(-1)
            elif due:
                # Dry the full lake that floods soonest
                _, dried = heapq.heappop(due)
                full.remove(dried)
                ans.append(dried)
            else:
                ans.append(1)
        return ans
