from string import ascii_lowercase


class Solution:
    # Time: O(26 * m * n)
    # Space: O(26 * m), where m = len(evil)
    def find_good_strings(self, n: int, s1: str, s2: str, evil: str) -> int:
        del n
        mod = 1_000_000_007
        m = len(evil)

        # KMP automaton: step[k][c] is the matched length of evil after reading c
        step: list[dict[str, int]] = []
        fallback = 0
        for k, expected in enumerate(evil):
            row = dict(step[fallback]) if k else dict.fromkeys(ascii_lowercase, 0)
            row[expected] = k + 1
            step.append(row)
            if k:
                fallback = step[fallback][expected]

        # state: (matched length, still equal to s1, still equal to s2) -> prefix count
        states: dict[tuple[int, bool, bool], int] = {(0, True, True): 1}
        for low, high in zip(s1, s2, strict=True):
            following: dict[tuple[int, bool, bool], int] = {}
            for (matched, on_low, on_high), count in states.items():
                first = low if on_low else "a"
                last = high if on_high else "z"
                for char in ascii_lowercase[ord(first) - ord("a") : ord(last) - ord("a") + 1]:
                    length = step[matched][char]
                    if length == m:
                        continue
                    key = (length, on_low and char == first, on_high and char == last)
                    following[key] = (following.get(key, 0) + count) % mod
            states = following

        return sum(states.values()) % mod
