class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def paths_with_max_score(self, board: list[str]) -> list[int]:
        mod = 1_000_000_007
        n = len(board)
        # Best score from E to each cell of the previous row, -1 if unreachable
        scores = [-1] * n
        ways = [0] * n
        for r, row in enumerate(board):
            diag_score, diag_ways = -1, 0
            for c, cell in enumerate(row):
                up_score, up_ways = scores[c], ways[c]
                if r == 0 and c == 0:
                    scores[c], ways[c] = 0, 1
                else:
                    candidates = [(up_score, up_ways), (diag_score, diag_ways)]
                    if c:
                        candidates.append((scores[c - 1], ways[c - 1]))
                    best = max(score for score, _ in candidates)
                    if cell == "X" or best < 0:
                        scores[c], ways[c] = -1, 0
                    else:
                        gain = 0 if cell == "S" else int(cell)
                        scores[c] = best + gain
                        ways[c] = sum(w for score, w in candidates if score == best) % mod
                diag_score, diag_ways = up_score, up_ways
        return [scores[-1], ways[-1]] if scores[-1] >= 0 else [0, 0]
