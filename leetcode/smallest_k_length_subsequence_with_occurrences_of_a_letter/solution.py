class Solution:
    # Time: O(n)
    # Space: O(k)
    def smallest_subsequence(self, s: str, k: int, letter: str, repetition: int) -> str:
        stack: list[str] = []
        kept = 0  # copies of letter in the stack
        remaining = s.count(letter)  # copies of letter in s[i:]
        for i, c in enumerate(s):
            while (
                stack
                and stack[-1] > c
                and len(stack) + len(s) - i > k
                and (stack[-1] != letter or kept + remaining > repetition)
            ):
                kept -= stack.pop() == letter
            if c == letter:
                remaining -= 1
                if len(stack) < k:
                    stack.append(c)
                    kept += 1
            elif k - len(stack) > max(0, repetition - kept):
                stack.append(c)
        return "".join(stack)
