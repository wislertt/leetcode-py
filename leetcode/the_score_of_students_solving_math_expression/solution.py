class Solution:
    # Interval DP over the digits. Sums and products above 1000 are clamped to 1001, not
    # dropped, because a later multiplication by 0 can still bring them back into range.
    # Time: O(m^3 * v^2 + m + n), m digits, v = 1001 distinct values, n answers
    # Space: O(m^2 * v + n)
    def score_of_students(self, s: str, answers: list[int]) -> int:
        cap = 1001
        digits = [int(c) for c in s[::2]]
        ops = s[1::2]

        total, term = 0, digits[0]
        for op, digit in zip(ops, digits[1:], strict=True):
            if op == "*":
                term *= digit
            else:
                total, term = total + term, digit
        correct = total + term

        m = len(digits)
        dp: list[list[set[int]]] = [[set() for _ in range(m)] for _ in range(m)]
        for i in range(m - 1, -1, -1):
            dp[i][i].add(digits[i])
            for j in range(i + 1, m):
                for k in range(i, j):
                    left, right = dp[i][k], dp[k + 1][j]
                    if ops[k] == "+":
                        dp[i][j].update(min(a + b, cap) for a in left for b in right)
                    else:
                        dp[i][j].update(min(a * b, cap) for a in left for b in right)

        wrong = dp[0][m - 1]
        return sum(5 if a == correct else 2 if a in wrong else 0 for a in answers)
