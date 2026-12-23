import bisect


class Solution:
    # Time: O(n log(n / k + 1))
    # Space: O(n / k)
    def k_increasing(self, arr: list[int], k: int) -> int:
        kept = 0
        for start in range(k):
            tails: list[int] = []
            for i in range(start, len(arr), k):
                pos = bisect.bisect_right(tails, arr[i])
                if pos == len(tails):
                    tails.append(arr[i])
                else:
                    tails[pos] = arr[i]
            kept += len(tails)
        return len(arr) - kept
