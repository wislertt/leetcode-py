class Solution:
    # Time: O(n)
    # Space: O(1)
    def num_ways(self, s: str) -> int:
        mod = 1_000_000_007
        total = s.count("1")
        if total % 3:
            return 0
        if total == 0:
            return (len(s) - 1) * (len(s) - 2) // 2 % mod
        third = total // 3
        seen = first_gap = second_gap = 0
        for char in s:
            if char == "1":
                seen += 1
            # Each position holding exactly `third` or `2 * third` ones is a valid cut
            if seen == third:
                first_gap += 1
            elif seen == 2 * third:
                second_gap += 1
        return first_gap * second_gap % mod
