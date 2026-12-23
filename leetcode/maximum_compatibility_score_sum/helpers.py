def run_max_compatibility_sum(
    solution_class: type, students: list[list[int]], mentors: list[list[int]]
):
    implementation = solution_class()
    return implementation.max_compatibility_sum(students, mentors)


def assert_max_compatibility_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
