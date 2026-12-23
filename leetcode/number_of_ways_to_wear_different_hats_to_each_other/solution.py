class Solution:
    # Time: O(n * h * 2^n + L) for n people, h = 40 hats and L preferences in total
    # Space: O(2^n + L)
    def number_ways(self, hats: list[list[int]]) -> int:
        mod = 1_000_000_007
        people_by_hat: dict[int, list[int]] = {}
        for person, preferred in enumerate(hats):
            for hat in preferred:
                people_by_hat.setdefault(hat, []).append(person)

        # ways[mask] counts assignments where exactly the people in mask wear a hat
        ways = [1] + [0] * ((1 << len(hats)) - 1)
        for people in people_by_hat.values():
            # Descending order keeps each hat from being worn twice, as masks only grow
            for mask in range(len(ways) - 1, -1, -1):
                if not ways[mask]:
                    continue
                for person in people:
                    if not mask & (1 << person):
                        taken = mask | (1 << person)
                        ways[taken] = (ways[taken] + ways[mask]) % mod
        return ways[-1]
