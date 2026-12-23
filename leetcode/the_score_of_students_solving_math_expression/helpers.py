def run_score_of_students(solution_class: type, s: str, answers: list[int]):
    implementation = solution_class()
    return implementation.score_of_students(s, answers)


def assert_score_of_students(result: int, expected: int) -> bool:
    assert result == expected
    return True
