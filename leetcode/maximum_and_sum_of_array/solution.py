class Solution:
    # Time: O(k * 3^k), k = num_slots, n <= 2k
    # Space: O(3^k)
    def maximum_and_sum(self, nums: list[int], num_slots: int) -> int:
        # state: base-3 number, digit s is how many numbers slot s + 1 holds
        size = 3**num_slots
        best = [-1] * size
        best[0] = 0
        answer = 0
        for state in range(size):
            placed, rest = 0, state
            while rest:
                rest, digit = divmod(rest, 3)
                placed += digit
            if placed == len(nums):
                answer = max(answer, best[state])
            if placed >= len(nums):
                continue
            power = 1
            for slot in range(1, num_slots + 1):
                if state // power % 3 < 2:
                    value = best[state] + (nums[placed] & slot)
                    best[state + power] = max(best[state + power], value)
                power *= 3
        return answer
