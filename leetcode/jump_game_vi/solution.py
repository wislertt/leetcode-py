from collections import deque


class Solution:
    # Time: O(n)
    # Space: O(min(n, k))
    def max_result(self, nums: list[int], k: int) -> int:
        score = nums[0]
        # (index, best score) pairs in the window, scores strictly decreasing
        window: deque[tuple[int, int]] = deque([(0, score)])
        for i in range(1, len(nums)):
            if window[0][0] < i - k:
                window.popleft()
            score = nums[i] + window[0][1]
            while window and window[-1][1] <= score:
                window.pop()
            window.append((i, score))
        return score
