class Solution:
    # Time: O(m * n), m queries each scanning a slice of at most n numbers
    # Space: O(n + m), one slice and its set, plus the m answers
    def check_arithmetic_subarrays(
        self, nums: list[int], left: list[int], right: list[int]
    ) -> list[bool]:
        def is_arithmetic(values: list[int]) -> bool:
            low, high = min(values), max(values)
            step, remainder = divmod(high - low, len(values) - 1)
            if remainder:
                return False
            if step == 0:
                return True
            # n distinct terms of the progression low..high must cover all of it
            seen = set(values)
            return len(seen) == len(values) and all((v - low) % step == 0 for v in seen)

        return [
            is_arithmetic(nums[start : end + 1]) for start, end in zip(left, right, strict=True)
        ]
