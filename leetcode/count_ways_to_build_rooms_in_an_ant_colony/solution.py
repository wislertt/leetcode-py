class Solution:
    # Time: O(n + log(mod))
    # Space: O(n)
    def ways_to_build_rooms(self, prev_room: list[int]) -> int:
        mod = 1_000_000_007
        n = len(prev_room)
        children: list[list[int]] = [[] for _ in range(n)]
        for room in range(1, n):
            children[prev_room[room]].append(room)

        order = [0]
        for room in order:
            order.extend(children[room])

        # answer is n! over the product of all subtree sizes (hook length formula for trees)
        sizes = [1] * n
        numerator = denominator = 1
        for step, room in enumerate(reversed(order), start=1):
            numerator = numerator * step % mod
            denominator = denominator * sizes[room] % mod
            if room:
                sizes[prev_room[room]] += sizes[room]

        return numerator * pow(denominator, -1, mod) % mod
