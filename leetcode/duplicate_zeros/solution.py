class Solution:
    # Two pointers from the right: write is where arr[read] lands once zeros are doubled
    # Time: O(n)
    # Space: O(1)
    def duplicate_zeros(self, arr: list[int]) -> None:
        n = len(arr)
        write = n + arr.count(0)
        for read in range(n - 1, -1, -1):
            for _ in range(2 if arr[read] == 0 else 1):
                write -= 1
                if write < n:
                    arr[write] = arr[read]
