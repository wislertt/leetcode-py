class Solution:
    # Time: O(s * log n)
    # Space: O(s)
    def query_string(self, s: str, n: int) -> bool:
        # Any x <= n // 2 is a prefix of 2x in binary, so checking the upper half is enough
        half = n // 2
        width = n.bit_length()
        found: set[int] = set()

        for start in range(len(s)):
            value = 0
            for bit in s[start : start + width]:
                value = value * 2 + int(bit)
                if half < value <= n:
                    found.add(value)

        return len(found) == n - half
