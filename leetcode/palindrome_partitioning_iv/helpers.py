def run_check_partitioning(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.check_partitioning(s)


def assert_check_partitioning(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
