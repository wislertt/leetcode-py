class Solution:
    # Time: O(m * n)
    # Space: O(1)
    def maximum_wealth(self, accounts: list[list[int]]) -> int:
        return max(sum(customer) for customer in accounts)
