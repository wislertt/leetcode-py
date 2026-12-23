class Solution:
    # Hopcroft-Karp maximum bipartite matching
    # Time: O(m * n * sqrt(min(m, n)))
    # Space: O(m * n)
    def maximum_invitations(self, grid: list[list[int]]) -> int:
        girls = [[j for j, can_invite in enumerate(row) if can_invite] for row in grid]
        partner = [-1] * len(grid)
        owner = [-1] * len(grid[0])
        level: list[int] = []

        def build_levels() -> bool:
            level[:] = [0 if girl == -1 else -1 for girl in partner]
            queue = [boy for boy, girl in enumerate(partner) if girl == -1]
            found = False
            for boy in queue:
                for girl in girls[boy]:
                    other = owner[girl]
                    if other == -1:
                        found = True
                    elif level[other] == -1:
                        level[other] = level[boy] + 1
                        queue.append(other)
            return found

        def augment(boy: int) -> bool:
            for girl in girls[boy]:
                other = owner[girl]
                if other == -1 or (level[other] == level[boy] + 1 and augment(other)):
                    partner[boy] = girl
                    owner[girl] = boy
                    return True
            level[boy] = -1
            return False

        total = 0
        while build_levels():
            total += sum(augment(boy) for boy, girl in enumerate(partner) if girl == -1)
        return total
