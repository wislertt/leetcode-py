def run_num_sub(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.num_sub(s)


def assert_num_sub(result: int, expected: int) -> bool:
    assert result == expected
    return True
