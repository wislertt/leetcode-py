class Solution:
    # Time: O(2^m * n) for m skills and n people
    # Space: O(2^m + n)
    def smallest_sufficient_team(self, req_skills: list[str], people: list[list[str]]) -> list[int]:
        bit = {skill: 1 << i for i, skill in enumerate(req_skills)}
        masks = [sum(bit[skill] for skill in skills) for skills in people]
        full = (1 << len(req_skills)) - 1
        # Skill sets reached with the fewest people: size, previous set, person added
        best: dict[int, tuple[int, int, int]] = {0: (0, 0, -1)}

        for covered in range(full):
            if covered not in best:
                continue
            size = best[covered][0] + 1
            # Someone must bring the lowest missing skill, so only its holders matter
            missing = ~covered & (covered + 1)
            for person, mask in enumerate(masks):
                if mask & missing:
                    merged = covered | mask
                    if merged not in best or size < best[merged][0]:
                        best[merged] = (size, covered, person)

        team: list[int] = []
        covered = full
        while covered:
            _, covered, person = best[covered]
            team.append(person)
        return team[::-1]
