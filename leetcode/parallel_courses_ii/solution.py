from itertools import combinations


class Solution:
    # Time: O(m + n * 2^n + k * 3^n) for m relations
    # Space: O(2^n + n)
    def min_number_of_semesters(self, n: int, relations: list[list[int]], k: int) -> int:
        prerequisites = [0] * n
        for previous, following in relations:
            prerequisites[following - 1] |= 1 << (previous - 1)

        goal = (1 << n) - 1
        frontier = [0]
        seen = {0}
        semesters = 0
        # BFS over sets of taken courses, one semester per level
        while goal not in seen:
            next_frontier: list[int] = []
            for taken in frontier:
                available = [
                    1 << course
                    for course, needed in enumerate(prerequisites)
                    if not taken >> course & 1 and needed & taken == needed
                ]
                # Taking more courses never hurts, so always fill the semester
                for chosen in combinations(available, min(k, len(available))):
                    state = taken | sum(chosen)
                    if state not in seen:
                        seen.add(state)
                        next_frontier.append(state)
            frontier = next_frontier
            semesters += 1
        return semesters
