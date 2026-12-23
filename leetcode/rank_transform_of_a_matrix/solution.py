from collections import defaultdict


class Solution:
    # Time: O(m * n * log(m * n)) for bucketing, sorting values, union-find and output
    # Space: O(m * n)
    def matrix_rank_transform(self, matrix: list[list[int]]) -> list[list[int]]:
        rows, cols = len(matrix), len(matrix[0])
        cells_by_value: defaultdict[int, list[tuple[int, int]]] = defaultdict(list)
        for r, row in enumerate(matrix):
            for c, value in enumerate(row):
                cells_by_value[value].append((r, c))

        # Nodes 0..rows-1 are rows, rows..rows+cols-1 are columns
        parent = list(range(rows + cols))
        line_rank = [0] * (rows + cols)
        answer = [[0] * cols for _ in range(rows)]

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for value in sorted(cells_by_value):
            cells = cells_by_value[value]
            for r, c in cells:
                parent[find(r)] = find(rows + c)

            group_rank: dict[int, int] = {}
            for r, c in cells:
                root = find(r)
                group_rank[root] = max(
                    group_rank.get(root, 0), line_rank[r] + 1, line_rank[rows + c] + 1
                )

            for r, c in cells:
                rank = group_rank[find(r)]
                answer[r][c] = line_rank[r] = line_rank[rows + c] = rank

            # Unlink the touched lines so the next value starts from singletons
            for r, c in cells:
                parent[r] = r
                parent[rows + c] = rows + c

        return answer
