from bisect import bisect_left, bisect_right


class Solution:
    # Time: O(m log m + n log m + n * min(n, m)), n = len(arr1), m = len(arr2)
    # Space: O(n + m)
    def make_array_increasing(self, arr1: list[int], arr2: list[int]) -> int:
        values = sorted(set(arr2))
        nums = [-1, *arr1, 10**9 + 1]
        next_value = [bisect_right(values, num) for num in nums]
        impossible = len(nums)
        # min_ops[i]: fewest replacements before i when nums[i] keeps its value
        min_ops = [0] * len(nums)

        for i in range(1, len(nums)):
            smaller = bisect_left(values, nums[i])
            best = min_ops[i - 1] if nums[i - 1] < nums[i] else impossible
            for replaced in range(1, min(i - 1, smaller) + 1):
                kept = i - replaced - 1
                if next_value[kept] + replaced <= smaller:
                    best = min(best, min_ops[kept] + replaced)
            min_ops[i] = best

        return min_ops[-1] if min_ops[-1] < impossible else -1
