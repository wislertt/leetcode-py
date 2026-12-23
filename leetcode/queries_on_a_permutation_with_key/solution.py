class Solution:
    # Time: O(m + (m + n) log(m + n)) for n queries
    # Space: O(m + n)
    def process_queries(self, queries: list[int], m: int) -> list[int]:
        n = len(queries)
        size = m + n
        # Fenwick tree over slots: n free front slots, then the m initial values
        tree = [0] * (size + 1)

        def add(i: int, delta: int) -> None:
            while i <= size:
                tree[i] += delta
                i += i & -i

        def count_before(i: int) -> int:
            i -= 1
            total = 0
            while i > 0:
                total += tree[i]
                i &= i - 1
            return total

        slot = [0] * (m + 1)
        for value in range(1, m + 1):
            slot[value] = n + value
            add(slot[value], 1)

        result: list[int] = []
        for front, query in zip(range(n, 0, -1), queries, strict=True):
            result.append(count_before(slot[query]))
            add(slot[query], -1)
            slot[query] = front
            add(front, 1)
        return result
