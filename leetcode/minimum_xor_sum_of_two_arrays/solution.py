class Solution:
    # Time: O(n^3)
    # Space: O(n)
    def minimum_xor_sum(self, nums1: list[int], nums2: list[int]) -> int:
        # Hungarian algorithm: min cost matching, row and column 0 are virtual
        n = len(nums1)
        row_potential = [0] * (n + 1)
        col_potential = [0] * (n + 1)
        owner = [0] * (n + 1)  # owner[col] is the row matched to col, 0 if free
        previous = [0] * (n + 1)

        for row in range(1, n + 1):
            owner[0] = row
            col = 0
            slack = [-1] * (n + 1)  # -1 means not reached yet
            used = [False] * (n + 1)
            while owner[col]:
                used[col] = True
                current = owner[col]
                delta, next_col = -1, 0
                for j in range(1, n + 1):
                    if used[j]:
                        continue
                    cost = nums1[current - 1] ^ nums2[j - 1]
                    reduced = cost - row_potential[current] - col_potential[j]
                    if slack[j] < 0 or reduced < slack[j]:
                        slack[j], previous[j] = reduced, col
                    if delta < 0 or slack[j] < delta:
                        delta, next_col = slack[j], j
                for j in range(n + 1):
                    if used[j]:
                        row_potential[owner[j]] += delta
                        col_potential[j] -= delta
                    elif slack[j] >= 0:
                        slack[j] -= delta
                col = next_col
            while col:
                owner[col] = owner[previous[col]]
                col = previous[col]

        return sum(nums1[owner[j] - 1] ^ nums2[j - 1] for j in range(1, n + 1))
