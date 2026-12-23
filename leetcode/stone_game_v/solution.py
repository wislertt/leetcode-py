class Solution:
    # Time: O(n^2)
    # Space: O(n^2)
    def stone_game_v(self, stone_value: list[int]) -> int:
        n = len(stone_value)
        prefix = [0]
        for value in stone_value:
            prefix.append(prefix[-1] + value)

        # score[i][j] is the answer for stones i..j
        score = [[0] * n for _ in range(n)]
        # keep_left[i][j]: max of sum(i..k) + score[i][k] over i <= k <= j
        keep_left = [[0] * n for _ in range(n)]
        # keep_right[i][j]: max of sum(k..j) + score[k][j] over i <= k <= j
        keep_right = [[0] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            keep_left[i][i] = keep_right[i][i] = stone_value[i]
            mid = i
            for j in range(i + 1, n):
                total = prefix[j + 1] - prefix[i]
                # First split whose left row holds at least half, it only moves right
                while 2 * (prefix[mid + 1] - prefix[i]) < total:
                    mid += 1
                half = 2 * (prefix[mid + 1] - prefix[i]) == total
                last_left = mid if half else mid - 1
                best = keep_left[i][last_left] if last_left >= i else 0
                if mid < j:
                    best = max(best, keep_right[mid + 1][j])
                score[i][j] = best
                keep_left[i][j] = max(keep_left[i][j - 1], total + best)
                keep_right[i][j] = max(keep_right[i + 1][j], total + best)

        return score[0][n - 1]
