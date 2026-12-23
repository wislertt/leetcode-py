class Solution:
    # Time: O(n log m + m), n = len(instructions), m = max(instructions)
    # Space: O(m)
    def create_sorted_array(self, instructions: list[int]) -> int:
        mod = 1_000_000_007
        size = max(instructions)
        # Fenwick tree of the count of each inserted value
        tree = [0] * (size + 1)

        def count_up_to(value: int) -> int:
            count = 0
            while value > 0:
                count += tree[value]
                value &= value - 1
            return count

        total = 0
        for inserted, value in enumerate(instructions):
            total += min(count_up_to(value - 1), inserted - count_up_to(value))
            index = value
            while index <= size:
                tree[index] += 1
                index += index & -index
        return total % mod
