class Solution:
    # Time: O(m * n + m * 4^n)
    # Space: O(2^n)
    def max_students(self, seats: list[list[str]]) -> int:
        # best[mask] is the most students so far when the last row is filled as mask
        best = {0: 0}
        for row in seats:
            good = sum(1 << col for col, seat in enumerate(row) if seat == ".")
            current: dict[int, int] = {}
            for mask in range(1 << len(row)):
                if mask & ~good or mask & (mask << 1):
                    continue
                current[mask] = mask.bit_count() + max(
                    total
                    for above, total in best.items()
                    if not mask & (above << 1) and not mask & (above >> 1)
                )
            best = current
        return max(best.values())
