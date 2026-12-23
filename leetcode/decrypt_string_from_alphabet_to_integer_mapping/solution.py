class Solution:
    # Time: O(n)
    # Space: O(n) for the output
    def freq_alphabets(self, s: str) -> str:
        letters: list[str] = []
        i = len(s) - 1
        while i >= 0:
            if s[i] == "#":
                number = int(s[i - 2 : i])
                i -= 3
            else:
                number = int(s[i])
                i -= 1
            letters.append(chr(ord("a") + number - 1))
        return "".join(reversed(letters))
