class Solution:
    # Time: O(n)
    # Space: O(1) besides the returned substring
    def last_substring(self, s: str) -> str:
        n = len(s)
        best, rival, matched = 0, 1, 0
        while rival + matched < n:
            best_char, rival_char = s[best + matched], s[rival + matched]
            if best_char == rival_char:
                matched += 1
                continue
            if best_char > rival_char:
                rival += matched + 1
            else:
                # No start in best..best + matched can win, so skip them all to stay linear
                best = max(best + matched + 1, rival)
                rival = best + 1
            matched = 0
        return s[best:]
