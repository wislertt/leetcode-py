class Solution:
    # Time: O(n) to push, pop and scan n indices
    # Space: O(n) for best, stack and group
    def max_jumps(self, arr: list[int], d: int) -> int:
        n = len(arr)
        best = [1] * n
        stack: list[int] = []  # indices with non-increasing values
        for right in range(n + 1):
            while stack and (right == n or arr[stack[-1]] < arr[right]):
                value = arr[stack[-1]]
                group = [stack.pop()]
                while stack and arr[stack[-1]] == value:
                    group.append(stack.pop())
                # Equal values cannot reach each other, so they share both taller neighbours
                for i in group:
                    if right < n and right - i <= d:
                        best[right] = max(best[right], best[i] + 1)
                    if stack and i - stack[-1] <= d:
                        best[stack[-1]] = max(best[stack[-1]], best[i] + 1)
            stack.append(right)
        return max(best)
