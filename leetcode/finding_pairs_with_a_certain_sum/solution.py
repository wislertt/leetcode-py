from collections import Counter


class FindSumPairs:
    # Time: O(n + m) for n = len(nums1), m = len(nums2)
    # Space: O(n + m)
    def __init__(self, nums1: list[int], nums2: list[int]) -> None:
        self.freq1 = Counter(nums1)
        self.nums2 = list(nums2)
        self.freq2 = Counter(nums2)

    # Time: O(1) average
    # Space: O(1) amortized
    def add(self, index: int, val: int) -> None:
        old = self.nums2[index]
        self.freq2[old] -= 1
        if not self.freq2[old]:
            del self.freq2[old]
        self.nums2[index] = old + val
        self.freq2[old + val] += 1

    # Time: O(u) for u distinct values in nums1
    # Space: O(1)
    def count(self, tot: int) -> int:
        return sum(times * self.freq2.get(tot - num, 0) for num, times in self.freq1.items())
