def run_max_rep_opt1(solution_class: type, text: str):
    implementation = solution_class()
    return implementation.max_rep_opt1(text)


def assert_max_rep_opt1(result: int, expected: int) -> bool:
    assert result == expected
    return True
