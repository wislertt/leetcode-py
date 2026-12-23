class Solution:
    # Time: O(n^2)
    # Space: O(n^2)
    def number_of_combinations(self, num: str) -> int:
        mod = 1_000_000_007
        n = len(num)
        # common[i][j] is the length of the longest common prefix of num[i:] and num[j:]
        common = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, i, -1):
                if num[i] == num[j]:
                    common[i][j] = common[i + 1][j + 1] + 1

        # totals[end][size] counts splits of num[:end] whose last number has at most size digits
        totals = [[0]]
        for end in range(1, n + 1):
            row = [0] * (end + 1)
            for size in range(1, end + 1):
                start = end - size
                ways = 0
                if num[start] != "0":
                    if start == 0:
                        ways = 1
                    else:
                        ways = totals[start][min(size - 1, start)]
                        previous = start - size
                        if previous >= 0:
                            same = common[previous][start]
                            if same >= size or num[previous + same] < num[start + same]:
                                ways += totals[start][size] - totals[start][size - 1]
                row[size] = (row[size - 1] + ways) % mod
            totals.append(row)
        return totals[n][n]
