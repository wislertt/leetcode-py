def run_get_last_moment(solution_class: type, n: int, left: list[int], right: list[int]):
    implementation = solution_class()
    return implementation.get_last_moment(n, left, right)


def assert_get_last_moment(result: int, expected: int) -> bool:
    assert result == expected
    return True
