def run_minimum_swap(solution_class: type, s1: str, s2: str):
    implementation = solution_class()
    return implementation.minimum_swap(s1, s2)


def assert_minimum_swap(result: int, expected: int) -> bool:
    assert result == expected
    return True
