class Solution:
    # Time: O(n)
    # Space: O(1)
    def final_value_after_operations(self, operations: list[str]) -> int:
        # The middle character is the sign in all four operations
        return sum(1 if op[1] == "+" else -1 for op in operations)
