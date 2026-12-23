class Solution:
    # Time: O(n)
    # Space: O(n)
    def good_days_to_rob_bank(self, security: list[int], time: int) -> list[int]:
        n = len(security)
        rising = [0] * n  # length of the non-decreasing run starting at each day
        for i in range(n - 2, -1, -1):
            if security[i] <= security[i + 1]:
                rising[i] = rising[i + 1] + 1

        days: list[int] = []
        falling = 0  # length of the non-increasing run ending at day i
        for i in range(n):
            if i and security[i - 1] >= security[i]:
                falling += 1
            else:
                falling = 0
            if falling >= time and rising[i] >= time:
                days.append(i)
        return days
