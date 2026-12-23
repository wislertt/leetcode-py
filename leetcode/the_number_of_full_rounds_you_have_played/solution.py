class Solution:
    # Time: O(1)
    # Space: O(1)
    def number_of_rounds(self, login_time: str, logout_time: str) -> int:
        start = int(login_time[:2]) * 60 + int(login_time[3:])
        end = int(logout_time[:2]) * 60 + int(logout_time[3:])
        if end < start:
            end += 24 * 60
        # floor of end minus ceil of start, in 15-minute rounds
        return max(0, end // 15 - (start + 14) // 15)
