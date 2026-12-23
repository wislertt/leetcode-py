class Solution:
    # Time: O(n log(m * k)) for n buses, m = fastest trip time, k = total_trips
    # Space: O(1)
    def minimum_time(self, time: list[int], total_trips: int) -> int:
        low, high = 1, min(time) * total_trips
        while low < high:
            mid = (low + high) // 2
            if sum(mid // t for t in time) >= total_trips:
                high = mid
            else:
                low = mid + 1
        return low
