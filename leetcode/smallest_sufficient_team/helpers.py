def run_smallest_sufficient_team(
    solution_class: type, req_skills: list[str], people: list[list[str]]
):
    implementation = solution_class()
    return implementation.smallest_sufficient_team(req_skills, people)


def assert_smallest_sufficient_team(
    result: list[int], expected: list[int], req_skills: list[str], people: list[list[str]]
) -> bool:
    # Any smallest team is accepted, so check its size and coverage, not equality
    assert len(result) == len(expected)
    assert len(set(result)) == len(result)
    assert all(0 <= i < len(people) for i in result)
    assert {skill for i in result for skill in people[i]} == set(req_skills)
    return True
