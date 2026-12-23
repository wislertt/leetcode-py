class Solution:
    # Time: O(n * m), n = len(nums), m = 1001 values of x in [0, 1000]
    # Space: O(m)
    def minimum_operations(self, nums: list[int], start: int, goal: int) -> int:
        seen = {start}
        frontier = [start]
        steps = 0
        while frontier:
            steps += 1
            next_frontier: list[int] = []
            for x in frontier:
                for num in nums:
                    for value in (x + num, x - num, x ^ num):
                        if value == goal:
                            return steps
                        if 0 <= value <= 1000 and value not in seen:
                            seen.add(value)
                            next_frontier.append(value)
            frontier = next_frontier
        return -1
