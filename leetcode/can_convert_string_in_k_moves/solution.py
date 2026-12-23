class Solution:
    # Time: O(n) for strings of length n
    # Space: O(1), one counter per shift amount
    def can_convert_string(self, s: str, t: str, k: int) -> bool:
        if len(s) != len(t):
            return False

        used = [0] * 26
        for source, target in zip(s, t, strict=True):
            shift = (ord(target) - ord(source)) % 26
            if shift == 0:
                continue
            if shift + 26 * used[shift] > k:
                return False
            used[shift] += 1
        return True
