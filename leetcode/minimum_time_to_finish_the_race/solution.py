class Solution:
    # Time: O((t + n) * min(n, log c)) for t tires, n laps and change time c
    # Space: O(n)
    def minimum_finish_time(self, tires: list[list[int]], change_time: int, num_laps: int) -> int:
        # stint[i] is the cheapest run of i + 1 laps on one tire
        stint: list[int] = []
        for first, ratio in tires:
            lap = total = first
            laps = 0
            # A lap this slow is never worth it: a fresh tire of the same type is no slower
            while laps < num_laps and lap < change_time + first:
                if laps == len(stint):
                    stint.append(total)
                else:
                    stint[laps] = min(stint[laps], total)
                laps += 1
                lap *= ratio
                total += lap

        # The start needs no change, so it cancels the change added before the first stint
        best = [-change_time]
        for done in range(1, num_laps + 1):
            fastest = min(best[done - size] + cost for size, cost in enumerate(stint[:done], 1))
            best.append(change_time + fastest)
        return best[num_laps]
