class Solution:
    # Time: O(n)
    # Space: O(n)
    def find_maximums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [0] * n
        stack: list[int] = []  # indices with strictly increasing values

        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] >= nums[i]):
                value = nums[stack.pop()]
                width = i - stack[-1] - 1 if stack else i
                ans[width - 1] = max(ans[width - 1], value)
            stack.append(i)

        # A minimum of a longer window also bounds every shorter window from below
        for i in range(n - 2, -1, -1):
            ans[i] = max(ans[i], ans[i + 1])

        return ans
