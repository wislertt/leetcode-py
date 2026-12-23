class Solution:
    # Reverse rolling hash: the lowest power sits at the window start, so slide right to left.
    # Time: O(n + log k)
    # Space: O(k) for the returned substring
    def sub_str_hash(self, s: str, power: int, modulo: int, k: int, hash_value: int) -> str:
        top = pow(power, k, modulo)
        base = ord("a") - 1
        window = 0
        start = 0
        for i in range(len(s) - 1, -1, -1):
            window = window * power + ord(s[i]) - base
            if i + k < len(s):
                window -= (ord(s[i + k]) - base) * top
            window %= modulo
            if i + k <= len(s) and window == hash_value:
                start = i
        return s[start : start + k]
