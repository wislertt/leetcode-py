class Solution:
    # Time: O(n)
    # Space: O(1)
    def get_max_len(self, nums: list[int]) -> int:
        positive = negative = best = 0
        for num in nums:
            if num == 0:
                positive = negative = 0
                continue
            if num < 0:
                positive, negative = negative, positive
                positive = positive + 1 if positive else 0
                negative += 1
            else:
                positive += 1
                negative = negative + 1 if negative else 0
            best = max(best, positive)
        return best
