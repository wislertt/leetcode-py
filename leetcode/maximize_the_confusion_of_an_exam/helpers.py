def run_max_consecutive_answers(solution_class: type, answer_key: str, k: int):
    implementation = solution_class()
    return implementation.max_consecutive_answers(answer_key, k)


def assert_max_consecutive_answers(result: int, expected: int) -> bool:
    assert result == expected
    return True
