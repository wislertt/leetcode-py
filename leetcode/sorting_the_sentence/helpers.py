def run_sort_sentence(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.sort_sentence(s)


def assert_sort_sentence(result: str, expected: str) -> bool:
    assert result == expected
    return True
