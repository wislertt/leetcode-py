class Solution:
    # Time: O(9^d), d = digits of n (at most 7 digits searched here)
    # Space: O(d)
    def next_beautiful_number(self, n: int) -> int:
        counts = [0] * 10

        def search(value: int, slots: int, owed: int) -> int:
            if slots == 0:
                return value if value > n else -1
            for digit in range(1, 10):
                if counts[digit] == digit:
                    continue
                next_owed = owed - 1 if counts[digit] else owed + digit - 1
                if next_owed > slots - 1:
                    continue
                counts[digit] += 1
                found = search(value * 10 + digit, slots - 1, next_owed)
                counts[digit] -= 1
                if found != -1:
                    return found
            return -1

        length = len(str(n))
        found = search(0, length, 0)
        return found if found != -1 else search(0, length + 1, 0)
