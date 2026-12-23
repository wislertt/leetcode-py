class Solution:
    # Time: O(n + k log n)
    # Space: O(n + k)
    def longest_repeating(
        self, s: str, query_characters: str, query_indices: list[int]
    ) -> list[int]:
        # Segment tree: longest run touching each node's left end, right end, and anywhere in it
        size = 1 << (len(s) - 1).bit_length()
        # Padding leaves hold "" and length 0, so no run extends into them
        chars = [*s, *[""] * (size - len(s))]
        leaves = [*[1] * len(s), *[0] * (size - len(s))]
        prefix = [*[0] * size, *leaves]
        suffix = prefix.copy()
        best = prefix.copy()

        def pull(node: int, half: int) -> None:
            left, right = 2 * node, 2 * node + 1
            # First index of the right child's segment
            mid = (right * half) - size
            joined = chars[mid - 1] == chars[mid]
            prefix[node] = prefix[left]
            suffix[node] = suffix[right]
            best[node] = max(best[left], best[right])
            if not joined:
                return
            if prefix[left] == half:
                prefix[node] += prefix[right]
            if suffix[right] == half:
                suffix[node] += suffix[left]
            best[node] = max(best[node], suffix[left] + prefix[right])

        half, start = 1, size // 2
        while start:
            for node in range(start, 2 * start):
                pull(node, half)
            half, start = 2 * half, start // 2

        lengths: list[int] = []
        for char, index in zip(query_characters, query_indices, strict=True):
            chars[index] = char
            node, half = (size + index) // 2, 1
            while node:
                pull(node, half)
                node, half = node // 2, 2 * half
            lengths.append(best[1])
        return lengths
