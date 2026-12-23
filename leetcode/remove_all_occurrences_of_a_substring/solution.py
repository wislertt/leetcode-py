class Solution:
    # Time: O(n + m)
    # Space: O(n + m)
    def remove_occurrences(self, s: str, part: str) -> str:
        # KMP failure table of part
        fail = [0] * len(part)
        k = 0
        for i in range(1, len(part)):
            while k and part[i] != part[k]:
                k = fail[k - 1]
            if part[i] == part[k]:
                k += 1
            fail[i] = k

        # Stack of kept chars with the match length after each, so a removal restores state
        chars: list[str] = []
        matched: list[int] = []
        for char in s:
            k = matched[-1] if matched else 0
            while k and char != part[k]:
                k = fail[k - 1]
            if char == part[k]:
                k += 1
            chars.append(char)
            matched.append(k)
            if k == len(part):
                del chars[-k:]
                del matched[-k:]
        return "".join(chars)
