class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def min_moves_to_make_palindrome(self, s: str) -> int:
        n = len(s)
        positions: dict[str, list[int]] = {}
        for i, ch in enumerate(s):
            positions.setdefault(ch, []).append(i)

        # Pair the k-th occurrence of a character with its k-th from the end
        partner = [-1] * n
        for found in positions.values():
            for k in range(len(found) // 2):
                partner[found[k]] = found[-1 - k]

        # The pair that opens first goes outermost; an unpaired character stays in the middle
        target = [n // 2] * n
        rank = 0
        for left, right in enumerate(partner):
            if right >= 0:
                target[left] = rank
                target[right] = n - 1 - rank
                rank += 1

        # The answer is the number of inversions in the target positions (Fenwick tree)
        tree = [0] * (n + 1)
        moves = 0
        for seen, goal in enumerate(target):
            i = goal + 1
            not_greater = 0
            while i > 0:
                not_greater += tree[i]
                i &= i - 1
            moves += seen - not_greater
            i = goal + 1
            while i <= n:
                tree[i] += 1
                i += i & -i
        return moves
