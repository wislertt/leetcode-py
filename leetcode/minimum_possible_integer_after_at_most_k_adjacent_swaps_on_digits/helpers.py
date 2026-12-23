def run_min_integer(solution_class: type, num: str, k: int):
    implementation = solution_class()
    return implementation.min_integer(num, k)


def assert_min_integer(result: str, expected: str) -> bool:
    assert result == expected
    return True
