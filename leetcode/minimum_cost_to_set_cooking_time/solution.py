class Solution:
    # Time: O(1)
    # Space: O(1)
    def min_cost_set_time(
        self, start_at: int, move_cost: int, push_cost: int, target_seconds: int
    ) -> int:
        minutes, seconds = divmod(target_seconds, 60)
        costs: list[int] = []
        for m, s in ((minutes, seconds), (minutes - 1, seconds + 60)):
            if not (0 <= m <= 99 and s <= 99):
                continue
            cost, finger = 0, str(start_at)
            for digit in str(m * 100 + s):
                if digit != finger:
                    cost += move_cost
                    finger = digit
                cost += push_cost
            costs.append(cost)
        return min(costs)
