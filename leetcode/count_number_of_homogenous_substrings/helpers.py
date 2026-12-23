def run_count_homogenous(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.count_homogenous(s)


def assert_count_homogenous(result: int, expected: int) -> bool:
    assert result == expected
    return True
