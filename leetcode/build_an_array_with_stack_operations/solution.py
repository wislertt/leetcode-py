class Solution:
    # Time: O(m + t) where m = len(target) and t = target[-1] <= n
    # Space: O(t) for the returned operations
    def build_array(self, target: list[int], n: int) -> list[str]:
        del n
        operations: list[str] = []
        next_value = 1
        for value in target:
            # Each skipped stream number is pushed and popped straight away
            operations.extend(["Push", "Pop"] * (value - next_value))
            operations.append("Push")
            next_value = value + 1
        return operations
