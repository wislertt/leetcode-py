class Solution:
    # Time: O(n)
    # Space: O(n) - the output, plus O(1) for the depth counter
    def remove_outer_parentheses(self, s: str) -> str:
        kept: list[str] = []
        depth = 0
        for char in s:
            if char == ")":
                depth -= 1
            if depth > 0:
                kept.append(char)
            if char == "(":
                depth += 1
        return "".join(kept)
