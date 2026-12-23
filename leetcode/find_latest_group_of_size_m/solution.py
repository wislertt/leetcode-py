class Solution:
    # Time: O(n)
    # Space: O(n)
    def find_latest_step(self, arr: list[int], m: int) -> int:
        n = len(arr)
        if m == n:
            return n

        # length[i] is current only at the two ends of a group
        length = [0] * (n + 2)
        groups_of_m = 0
        latest = -1
        for step, position in enumerate(arr, 1):
            left, right = length[position - 1], length[position + 1]
            merged = left + 1 + right
            length[position - left] = length[position + right] = merged
            groups_of_m += (merged == m) - (left == m) - (right == m)
            if groups_of_m:
                latest = step
        return latest
