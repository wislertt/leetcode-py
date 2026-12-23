def run_get_smallest_string(solution_class: type, n: int, k: int):
    implementation = solution_class()
    return implementation.get_smallest_string(n, k)


def assert_get_smallest_string(result: str, expected: str) -> bool:
    assert result == expected
    return True
