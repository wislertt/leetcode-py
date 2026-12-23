class Solution:
    # Time: O(n)
    # Space: O(1)
    def prev_perm_opt1(self, arr: list[int]) -> list[int]:
        # Find pivot (rightmost descending pair)
        i = len(arr) - 2
        while i >= 0 and arr[i] <= arr[i + 1]:
            i -= 1
        if i < 0:
            return arr

        # The suffix is non-decreasing: take its largest value < pivot, leftmost among duplicates
        j = len(arr) - 1
        while arr[j] >= arr[i] or arr[j] == arr[j - 1]:
            j -= 1

        arr[i], arr[j] = arr[j], arr[i]
        return arr
