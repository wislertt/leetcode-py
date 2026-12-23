class Solution:
    # Time: O(n^2)
    # Space: O(n^2)
    def distinct_echo_substrings(self, text: str) -> int:
        n = len(text)
        mod = (1 << 61) - 1
        base = 131_542_891
        prefix = [0] * (n + 1)
        power = [1] * (n + 1)
        for i, char in enumerate(text):
            prefix[i + 1] = (prefix[i] * base + ord(char)) % mod
            power[i + 1] = power[i] * base % mod

        seen: set[tuple[int, int]] = set()
        for half in range(1, n // 2 + 1):
            # run counts consecutive positions where text[i] == text[i + half]
            run = 0
            for i in range(n - half):
                run = run + 1 if text[i] == text[i + half] else 0
                if run >= half:
                    start = i - half + 1
                    value = (prefix[start + half] - prefix[start] * power[half]) % mod
                    seen.add((half, value))
        return len(seen)
