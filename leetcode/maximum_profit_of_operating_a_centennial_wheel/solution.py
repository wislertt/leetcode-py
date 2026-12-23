class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_operations_max_profit(
        self, customers: list[int], boarding_cost: int, running_cost: int
    ) -> int:
        waiting = profit = best = 0
        answer = -1
        for rotation, arrived in enumerate(customers, start=1):
            waiting += arrived
            boarded = min(4, waiting)
            waiting -= boarded
            profit += boarded * boarding_cost - running_cost
            if profit > best:
                best, answer = profit, rotation

        # Only the queue remains: take every full gondola at once, then the leftover
        full, leftover = divmod(waiting, 4)
        profit += full * (4 * boarding_cost - running_cost)
        if profit > best:
            best, answer = profit, len(customers) + full
        if leftover and profit + leftover * boarding_cost - running_cost > best:
            answer = len(customers) + full + 1
        return answer
