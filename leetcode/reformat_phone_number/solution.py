class Solution:
    # Time: O(n)
    # Space: O(n)
    def reformat_number(self, number: str) -> str:
        digits = "".join(c for c in number if c.isdigit())
        blocks: list[str] = []
        start = 0
        while len(digits) - start > 4:
            blocks.append(digits[start : start + 3])
            start += 3
        if len(digits) - start == 4:
            blocks.extend((digits[start : start + 2], digits[start + 2 :]))
        else:
            blocks.append(digits[start:])
        return "-".join(blocks)
