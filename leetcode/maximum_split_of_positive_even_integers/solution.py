class Solution:
    # Time: O(sqrt(n)) for n = final_sum, one step per part taken
    # Space: O(sqrt(n)) for the output list
    def maximum_even_split(self, final_sum: int) -> list[int]:
        if final_sum % 2:
            return []
        parts: list[int] = []
        remaining = final_sum
        part = 2
        while part <= remaining:
            parts.append(part)
            remaining -= part
            part += 2
        # The leftover is smaller than the next part, so grow the largest one
        parts[-1] += remaining
        return parts
