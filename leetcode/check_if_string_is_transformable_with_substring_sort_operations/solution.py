class Solution:
    # Time: O(n), at most 10 digit checks per character of s and t
    # Space: O(n) for the positions of each digit
    def is_transformable(self, s: str, t: str) -> bool:
        # positions of each digit, leftmost on top of its stack
        positions: list[list[int]] = [[] for _ in range(10)]
        for i in range(len(s) - 1, -1, -1):
            positions[int(s[i])].append(i)

        for char in t:
            digit = int(char)
            if not positions[digit]:
                return False
            index = positions[digit].pop()
            # a digit can move left only past larger digits
            if any(stack and stack[-1] < index for stack in positions[:digit]):
                return False
        return True
