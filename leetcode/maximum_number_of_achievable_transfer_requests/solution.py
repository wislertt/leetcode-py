class Solution:
    # Time: O(m + 2^(m / 2) * n), m = len(requests)
    # Space: O(m + 2^(m / 2) * n)
    def maximum_requests(self, n: int, requests: list[list[int]]) -> int:
        # Meet in the middle: a half's net change must be cancelled by the other half
        def best_counts(part: list[list[int]]) -> dict[tuple[int, ...], int]:
            best = {(0,) * n: 0}
            for source, target in part:
                for change, count in list(best.items()):
                    shifted = list(change)
                    shifted[source] -= 1
                    shifted[target] += 1
                    key = tuple(shifted)
                    best[key] = max(best.get(key, 0), count + 1)
            return best

        half = len(requests) // 2
        left = best_counts(requests[:half])
        right = best_counts(requests[half:])
        return max(
            count + right[needed]
            for change, count in left.items()
            if (needed := tuple(-value for value in change)) in right
        )
