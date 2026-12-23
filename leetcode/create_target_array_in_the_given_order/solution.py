class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def create_target_array(self, nums: list[int], index: list[int]) -> list[int]:
        n = len(nums)
        # Fenwick tree over the final slots, each free: node i covers i & -i slots
        free = [i & -i for i in range(n + 1)]
        target = [0] * n
        # In reverse, each value takes the index-th slot that later insertions left free
        for value, position in zip(reversed(nums), reversed(index), strict=True):
            slot, remaining = 0, position + 1
            for shift in range(n.bit_length() - 1, -1, -1):
                step = slot + (1 << shift)
                if step <= n and free[step] < remaining:
                    slot = step
                    remaining -= free[step]
            target[slot] = value
            node = slot + 1
            while node <= n:
                free[node] -= 1
                node += node & -node
        return target
