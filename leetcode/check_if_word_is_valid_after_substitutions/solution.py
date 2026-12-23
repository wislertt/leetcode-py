class Solution:
    # Time: O(n)
    # Space: O(n)
    def is_valid(self, s: str) -> bool:
        stack: list[str] = []
        for char in s:
            if char == "c":
                if stack[-2:] != ["a", "b"]:
                    return False
                del stack[-2:]
            else:
                stack.append(char)
        return not stack
