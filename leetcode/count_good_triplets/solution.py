class Solution:
    # Time: O(n^2 + n * v), v = max(arr) + 1
    # Space: O(v)
    def count_good_triplets(self, arr: list[int], a: int, b: int, c: int) -> int:
        top = max(arr)
        # below[x] counts the values seen before index j that are smaller than x
        below = [0] * (top + 2)
        count = 0
        for j, mid in enumerate(arr):
            for k in range(j + 1, len(arr)):
                last = arr[k]
                if abs(mid - last) > b:
                    continue
                low = max(0, mid - a, last - c)
                high = min(top, mid + a, last + c)
                if low <= high:
                    count += below[high + 1] - below[low]
            for x in range(mid + 1, top + 2):
                below[x] += 1
        return count
