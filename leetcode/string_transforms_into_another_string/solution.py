class Solution:
    # Time: O(n)
    # Space: O(1), at most 26 letters in the map and the set
    def can_convert(self, str1: str, str2: str) -> bool:
        if str1 == str2:
            return True

        # Breaking a cycle of conversions needs one letter that str2 does not use
        if len(set(str2)) == 26:
            return False

        target: dict[str, str] = {}
        return all(target.setdefault(a, b) == b for a, b in zip(str1, str2, strict=True))
