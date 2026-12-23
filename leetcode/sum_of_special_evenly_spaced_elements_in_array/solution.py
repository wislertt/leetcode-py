from math import isqrt


class Solution:
    # Sqrt decomposition, n = len(nums), q = len(queries)
    # Time: O((n + q) * sqrt(n))
    # Space: O(n + q)
    def solve(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        mod = 1_000_000_007
        n = len(nums)
        limit = isqrt(n)
        answer = [0] * len(queries)
        small_steps: dict[int, list[tuple[int, int]]] = {}
        for i, (x, y) in enumerate(queries):
            if y <= limit:
                small_steps.setdefault(y, []).append((i, x))
            else:
                answer[i] = sum(nums[x::y]) % mod
        for y, group in small_steps.items():
            suffix = nums.copy()
            for j in range(n - y - 1, -1, -1):
                suffix[j] += suffix[j + y]
            for i, x in group:
                answer[i] = suffix[x] % mod
        return answer
