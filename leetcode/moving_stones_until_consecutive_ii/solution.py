class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def num_moves_stones_ii(self, stones: list[int]) -> list[int]:
        positions = sorted(stones)
        n = len(positions)

        # The first move gives up one end gap, then each move can use up one free cell
        max_moves = max(positions[-1] - positions[1], positions[-2] - positions[0]) - n + 2

        min_moves = n
        left = 0
        for right, position in enumerate(positions):
            while position - positions[left] >= n:
                left += 1
            count = right - left + 1
            if count == n - 1 and position - positions[left] == n - 2:
                # The far stone cannot land beside a solid block, as it would stay an endpoint
                min_moves = min(min_moves, 2)
            else:
                min_moves = min(min_moves, n - count)

        return [min_moves, max_moves]
