from bisect import bisect_left


class Solution:
    # Time: O((n + k) log n) for sorting the rooms, building the tree and two walks per query
    # Space: O(n + k) for the sorted rooms, the tree and the answer
    def closest_room(self, rooms: list[list[int]], queries: list[list[int]]) -> list[int]:
        ordered = sorted(rooms)
        ids = [room_id for room_id, _ in ordered]
        leaves = 1 << len(ids).bit_length()
        # Max segment tree over room sizes in id order
        tree = [0] * (2 * leaves)
        tree[leaves : leaves + len(ids)] = [size for _, size in ordered]
        for node in range(leaves - 1, 0, -1):
            tree[node] = max(tree[2 * node], tree[2 * node + 1])

        def first_from(position: int, need: int) -> int:
            node = leaves + position
            while tree[node] < need:
                while node % 2:
                    node //= 2
                if not node:
                    return -1
                node += 1
            while node < leaves:
                node = 2 * node if tree[2 * node] >= need else 2 * node + 1
            return node - leaves

        def last_until(position: int, need: int) -> int:
            node = leaves + position
            while tree[node] < need:
                while not node % 2:
                    node //= 2
                if node == 1:
                    return -1
                node -= 1
            while node < leaves:
                node = 2 * node + 1 if tree[2 * node + 1] >= need else 2 * node
            return node - leaves

        answer: list[int] = []
        for preferred, min_size in queries:
            split = bisect_left(ids, preferred)
            right = first_from(split, min_size)
            left = last_until(split - 1, min_size) if split else -1
            found = [ids[i] for i in (left, right) if i >= 0]
            answer.append(min(((abs(i - preferred), i) for i in found), default=(0, -1))[1])
        return answer
