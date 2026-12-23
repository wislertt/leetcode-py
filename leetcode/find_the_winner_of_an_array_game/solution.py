class Solution:
    # Time: O(n)
    # Space: O(1)
    def get_winner(self, arr: list[int], k: int) -> int:
        winner = arr[0]
        wins = 0
        for i in range(1, len(arr)):
            if arr[i] > winner:
                winner = arr[i]
                wins = 1
            else:
                wins += 1
            if wins == k:
                break
        return winner
