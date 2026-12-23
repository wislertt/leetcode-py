class Solution:
    # Time: O(n)
    # Space: O(n)
    def get_distances(self, arr: list[int]) -> list[int]:
        result = [0] * len(arr)
        for order in (range(len(arr)), range(len(arr) - 1, -1, -1)):
            seen: dict[int, tuple[int, int]] = {}
            for i in order:
                count, total = seen.get(arr[i], (0, 0))
                result[i] += abs(i * count - total)
                seen[arr[i]] = (count + 1, total + i)
        return result
