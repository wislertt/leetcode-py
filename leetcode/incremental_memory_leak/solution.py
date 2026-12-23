class Solution:
    # Time: O(sqrt(memory1 + memory2))
    # Space: O(1)
    def mem_leak(self, memory1: int, memory2: int) -> list[int]:
        second = 1
        while second <= max(memory1, memory2):
            if memory1 >= memory2:
                memory1 -= second
            else:
                memory2 -= second
            second += 1
        return [second, memory1, memory2]
