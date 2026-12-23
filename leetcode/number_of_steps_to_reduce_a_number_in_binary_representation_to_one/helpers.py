def run_num_steps(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.num_steps(s)


def assert_num_steps(result: int, expected: int) -> bool:
    assert result == expected
    return True
