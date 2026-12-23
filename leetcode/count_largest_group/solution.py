class Solution:
    # Time: O(n log n)
    # Space: O(log n)
    def count_largest_group(self, n: int) -> int:
        # A digit sum is at most 9 per digit, so there are O(log n) groups
        sizes = [0] * (9 * len(str(n)) + 1)
        for number in range(1, n + 1):
            sizes[sum(map(int, str(number)))] += 1
        return sizes.count(max(sizes))
