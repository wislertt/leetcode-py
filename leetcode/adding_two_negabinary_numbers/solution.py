class Solution:
    # Time: O(m + n)
    # Space: O(m + n)
    def add_negabinary(self, arr1: list[int], arr2: list[int]) -> list[int]:
        i, j = len(arr1) - 1, len(arr2) - 1
        carry = 0
        digits: list[int] = []

        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += arr1[i]
                i -= 1
            if j >= 0:
                total += arr2[j]
                j -= 1
            digits.append(total & 1)
            # The next place is worth -2 times this one, so the carry flips sign
            carry = -(total >> 1)

        while len(digits) > 1 and digits[-1] == 0:
            digits.pop()
        return digits[::-1]
