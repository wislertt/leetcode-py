class Solution:
    # Time: O(n * log m), m is the largest element: at most about log m distinct ANDs end at each r
    # Space: O(log m)
    def closest_to_target(self, arr: list[int], target: int) -> int:
        best = abs(arr[0] - target)
        endings: set[int] = set()
        for value in arr:
            endings = {value & other for other in endings}
            endings.add(value)
            best = min(best, min(abs(result - target) for result in endings))
        return best
