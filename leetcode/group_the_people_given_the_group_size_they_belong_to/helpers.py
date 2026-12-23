def run_group_the_people(solution_class: type, group_sizes: list[int]):
    implementation = solution_class()
    return implementation.group_the_people(group_sizes)


def assert_group_the_people(
    result: list[list[int]], group_sizes: list[int], expected: list[list[int]]
) -> bool:
    # Any valid grouping is accepted, so check validity instead of equality
    people = sorted(person for group in result for person in group)
    assert people == list(range(len(group_sizes)))
    assert all(group_sizes[person] == len(group) for group in result for person in group)
    assert sorted(map(len, result)) == sorted(map(len, expected))
    return True
