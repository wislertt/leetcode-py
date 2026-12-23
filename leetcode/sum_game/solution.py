class Solution:
    # Time: O(n)
    # Space: O(1)
    def sum_game(self, num: str) -> bool:
        half = len(num) // 2
        diff = 0
        open_diff = 0
        open_total = 0
        for i, char in enumerate(num):
            sign = 1 if i < half else -1
            if char == "?":
                open_total += 1
                open_diff += sign
            else:
                diff += sign * int(char)
        # Bob mirrors pairs of moves, each worth 9 on the side with more open slots.
        return open_total % 2 == 1 or 2 * diff + 9 * open_diff != 0
