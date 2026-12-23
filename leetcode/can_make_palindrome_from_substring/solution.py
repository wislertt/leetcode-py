class Solution:
    # Time: O(n + q)
    # Space: O(n)
    def can_make_pali_queries(self, s: str, queries: list[list[int]]) -> list[bool]:
        # Bit c of masks[i] is the parity of letter c in s[:i]
        masks = [0]
        for char in s:
            masks.append(masks[-1] ^ (1 << (ord(char) - ord("a"))))

        # Each replacement fixes two letters with an odd count
        return [
            (masks[right + 1] ^ masks[left]).bit_count() // 2 <= k for left, right, k in queries
        ]
