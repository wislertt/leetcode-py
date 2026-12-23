class Solution:
    # Time: O(n), each number is pushed and popped at most once, plus an O(k) slice
    # Space: O(n) for the stack
    def most_competitive(self, nums: list[int], k: int) -> list[int]:
        # Monotonic stack: pop larger values while enough numbers remain to reach size k
        stack: list[int] = []
        removable = len(nums) - k
        for num in nums:
            while removable and stack and stack[-1] > num:
                stack.pop()
                removable -= 1
            stack.append(num)
        return stack[:k]
