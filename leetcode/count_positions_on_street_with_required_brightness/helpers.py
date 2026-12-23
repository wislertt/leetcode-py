def run_meet_requirement(
    solution_class: type, n: int, lights: list[list[int]], requirement: list[int]
):
    implementation = solution_class()
    return implementation.meet_requirement(n, lights, requirement)


def assert_meet_requirement(result: int, expected: int) -> bool:
    assert result == expected
    return True
