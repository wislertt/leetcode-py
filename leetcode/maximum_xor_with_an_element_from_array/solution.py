class Solution:
    # Time: O(n log n + q log q + (n + q) * B), B = 30 bits
    # Space: O(n * B + q)
    def maximize_xor(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        bits = range(29, -1, -1)
        values = sorted(nums)
        trie: list[list[int]] = [[0, 0]]
        answer = [-1] * len(queries)
        inserted = 0

        for i in sorted(range(len(queries)), key=lambda j: queries[j][1]):
            x, limit = queries[i]
            while inserted < len(values) and values[inserted] <= limit:
                node = 0
                for bit in bits:
                    side = (values[inserted] >> bit) & 1
                    if not trie[node][side]:
                        trie[node][side] = len(trie)
                        trie.append([0, 0])
                    node = trie[node][side]
                inserted += 1

            if not inserted:
                continue

            node = 0
            best = 0
            for bit in bits:
                side = ((x >> bit) & 1) ^ 1
                if trie[node][side]:
                    best |= 1 << bit
                else:
                    side ^= 1
                node = trie[node][side]
            answer[i] = best

        return answer
