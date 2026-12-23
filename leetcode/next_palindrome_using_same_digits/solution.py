class Solution:
    # Time: O(n)
    # Space: O(n)
    def next_palindrome(self, num: str) -> str:
        half = list(num[: len(num) // 2])
        pivot = len(half) - 2
        while pivot >= 0 and half[pivot] >= half[pivot + 1]:
            pivot -= 1
        if pivot < 0:
            return ""

        swap = len(half) - 1
        while half[swap] <= half[pivot]:
            swap -= 1
        half[pivot], half[swap] = half[swap], half[pivot]
        half[pivot + 1 :] = half[:pivot:-1]

        left = "".join(half)
        middle = num[len(half) : len(num) - len(half)]
        return left + middle + left[::-1]
