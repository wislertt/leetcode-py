class Solution:
    # Time: O(n)
    # Space: O(n)
    def sub_array_ranges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_of_extremes(sign: int) -> int:
            total = 0
            stack: list[int] = []
            for i in range(n + 1):
                # sign 1 sums the subarray maxima, sign -1 the minima
                while stack and (i == n or sign * nums[stack[-1]] <= sign * nums[i]):
                    j = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[j] * (j - left) * (i - j)
                stack.append(i)
            return total

        return sum_of_extremes(1) - sum_of_extremes(-1)
