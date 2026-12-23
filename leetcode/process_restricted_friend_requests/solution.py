class Solution:
    # Time: O((n + r + q) * n / w + q * alpha(n)), r restrictions, q requests, w bits per word
    # Space: O(n^2 / w + q)
    def friend_requests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))
        # Bitmasks per root: who is in the group, and who the group must never include
        members = [1 << person for person in range(n)]
        banned = [0] * n
        for x, y in restrictions:
            banned[x] |= 1 << y
            banned[y] |= 1 << x

        def find(person: int) -> int:
            while parent[person] != person:
                parent[person] = parent[parent[person]]
                person = parent[person]
            return person

        result: list[bool] = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            if root_u == root_v:
                result.append(True)
            elif banned[root_u] & members[root_v]:
                result.append(False)
            else:
                if members[root_u].bit_count() < members[root_v].bit_count():
                    root_u, root_v = root_v, root_u
                parent[root_v] = root_u
                members[root_u] |= members[root_v]
                banned[root_u] |= banned[root_v]
                result.append(True)
        return result
