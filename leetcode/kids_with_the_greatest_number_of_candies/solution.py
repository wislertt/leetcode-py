class Solution:
    # Time: O(n)
    # Space: O(n) for the result
    def kids_with_candies(self, candies: list[int], extra_candies: int) -> list[bool]:
        greatest = max(candies)
        return [count + extra_candies >= greatest for count in candies]
