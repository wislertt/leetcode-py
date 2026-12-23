def run_truncate_sentence(solution_class: type, s: str, k: int):
    implementation = solution_class()
    return implementation.truncate_sentence(s, k)


def assert_truncate_sentence(result: str, expected: str) -> bool:
    assert result == expected
    return True
