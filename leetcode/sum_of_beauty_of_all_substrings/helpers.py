def run_beauty_sum(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.beauty_sum(s)


def assert_beauty_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
