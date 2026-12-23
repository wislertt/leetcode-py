class Solution:
    # Time: O(n^2), n = len(num), from parsing the decimal string
    # Space: O(n)
    def to_hexspeak(self, num: str) -> str:
        hexspeak = format(int(num), "X").replace("0", "O").replace("1", "I")
        return hexspeak if set(hexspeak) <= set("ABCDEFIO") else "ERROR"
