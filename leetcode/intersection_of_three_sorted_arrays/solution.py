class Solution:
    # Time: O(n1 + n2 + n3)
    # Space: O(1) excluding the output
    def arrays_intersection(self, arr1: list[int], arr2: list[int], arr3: list[int]) -> list[int]:
        result: list[int] = []
        i = j = k = 0
        while i < len(arr1) and j < len(arr2) and k < len(arr3):
            a, b, c = arr1[i], arr2[j], arr3[k]
            if a == b == c:
                result.append(a)
            smallest = min(a, b, c)
            i += a == smallest
            j += b == smallest
            k += c == smallest
        return result
