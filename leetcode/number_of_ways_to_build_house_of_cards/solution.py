class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def house_of_cards(self, n: int) -> int:
        # Row sizes are distinct numbers 3k + 2, so this is a 0/1 knapsack
        ways = [1, *[0] * n]
        for cards in range(2, n + 1, 3):
            for total in range(n, cards - 1, -1):
                ways[total] += ways[total - cards]
        return ways[n]
