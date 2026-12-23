from collections import Counter


class Solution:
    # Time: O(n + k log k) where k is the number of distinct barcodes
    # Space: O(n)
    def rearrange_barcodes(self, barcodes: list[int]) -> list[int]:
        ordered = [
            barcode for barcode, count in Counter(barcodes).most_common() for _ in range(count)
        ]

        # Most frequent first, so a barcode that wraps to the odd slots never meets itself
        half = (len(ordered) + 1) // 2
        result = [0] * len(ordered)
        result[::2] = ordered[:half]
        result[1::2] = ordered[half:]
        return result
