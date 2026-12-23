class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def good_triplets(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        position = [0] * n
        for index, value in enumerate(nums2):
            position[value] = index

        # Fenwick tree over nums2 positions of the values already passed in nums1
        tree = [0] * (n + 1)
        total = 0
        for index, value in enumerate(nums1):
            middle = position[value]
            smaller = 0
            node = middle
            while node:
                smaller += tree[node]
                node &= node - 1
            larger = n - 1 - middle - (index - smaller)
            total += smaller * larger
            node = middle + 1
            while node <= n:
                tree[node] += 1
                node += node & -node
        return total
