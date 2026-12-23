def run_count_largest_group(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.count_largest_group(n)


def assert_count_largest_group(result: int, expected: int) -> bool:
    assert result == expected
    return True
