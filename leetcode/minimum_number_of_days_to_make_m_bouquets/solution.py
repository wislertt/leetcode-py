class Solution:
    # Time: O(n log d), d = max(bloom_day) - min(bloom_day) + 1
    # Space: O(1)
    def min_days(self, bloom_day: list[int], m: int, k: int) -> int:
        if m * k > len(bloom_day):
            return -1
        low, high = min(bloom_day), max(bloom_day)
        while low < high:
            day = (low + high) // 2
            bouquets = run = 0
            for bloom in bloom_day:
                run = run + 1 if bloom <= day else 0
                if run == k:
                    bouquets += 1
                    run = 0
            if bouquets >= m:
                high = day
            else:
                low = day + 1
        return low
