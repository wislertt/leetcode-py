from collections import deque


class Solution:
    # Time: O(2^d), d = 10 digits of the 32-bit limit, so constant under the constraints
    # Space: O(2^d)
    def find_integer(self, k: int, digit1: int, digit2: int) -> int:
        limit = 2**31 - 1
        digits = sorted({digit1, digit2})
        # BFS with ascending digits visits candidates in increasing order
        queue = deque(digit for digit in digits if digit)
        while queue:
            value = queue.popleft()
            if value > limit:
                break
            if value > k and value % k == 0:
                return value
            queue.extend(value * 10 + digit for digit in digits)
        return -1
