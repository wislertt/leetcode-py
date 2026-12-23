class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_sum_two_no_overlap(self, nums: list[int], first_len: int, second_len: int) -> int:
        def best_with_left_first(left_len: int, right_len: int) -> int:
            left = sum(nums[i] for i in range(left_len))
            right = sum(nums[i] for i in range(left_len, left_len + right_len))
            best_left = left
            best = left + right
            for end in range(left_len + right_len, len(nums)):
                split = end - right_len
                left += nums[split] - nums[split - left_len]
                right += nums[end] - nums[split]
                best_left = max(best_left, left)
                best = max(best, best_left + right)
            return best

        return max(
            best_with_left_first(first_len, second_len),
            best_with_left_first(second_len, first_len),
        )
