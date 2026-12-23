class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def get_maximum_consecutive(self, coins: list[int]) -> int:
        reachable = 1
        for coin in sorted(coins):
            if coin > reachable:
                break
            reachable += coin
        return reachable
