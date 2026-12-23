from collections import deque


class Solution:
    # Time: O(n log n + m log m), sorting; binary search adds O(min(n, m) log min(n, m))
    # Space: O(n + m)
    def max_task_assign(
        self, tasks: list[int], workers: list[int], pills: int, strength: int
    ) -> int:
        easiest = sorted(tasks)
        ranked = sorted(workers)

        def can_finish(count: int) -> bool:
            reachable: deque[int] = deque()
            pills_left = pills
            next_task = 0
            for index in range(len(ranked) - count, len(ranked)):
                worker = ranked[index]
                while next_task < count and easiest[next_task] <= worker + strength:
                    reachable.append(easiest[next_task])
                    next_task += 1
                if not reachable:
                    return False
                if reachable[0] <= worker:
                    reachable.popleft()
                elif pills_left:
                    # A pill goes to the hardest task this worker can then do
                    reachable.pop()
                    pills_left -= 1
                else:
                    return False
            return True

        low, high = 0, min(len(easiest), len(ranked))
        while low < high:
            mid = (low + high + 1) // 2
            if can_finish(mid):
                low = mid
            else:
                high = mid - 1
        return low
