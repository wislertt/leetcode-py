class Solution:
    # Time: O(n log n) to sort, then O(k) to take the strongest
    # Space: O(n + k) for the sorted copy and the output
    def get_strongest(self, arr: list[int], k: int) -> list[int]:
        ordered = sorted(arr)
        centre = ordered[(len(ordered) - 1) // 2]
        left, right = 0, len(ordered) - 1
        strongest: list[int] = []
        for _ in range(k):
            if ordered[right] - centre >= centre - ordered[left]:
                strongest.append(ordered[right])
                right -= 1
            else:
                strongest.append(ordered[left])
                left += 1
        return strongest
