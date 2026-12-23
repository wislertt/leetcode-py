class Solution:
    # Time: O(n)
    # Space: O(n)
    def restore_string(self, s: str, indices: list[int]) -> str:
        result = [""] * len(s)
        for char, index in zip(s, indices, strict=True):
            result[index] = char
        return "".join(result)
