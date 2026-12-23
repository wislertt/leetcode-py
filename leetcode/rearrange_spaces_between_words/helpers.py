def run_reorder_spaces(solution_class: type, text: str):
    implementation = solution_class()
    return implementation.reorder_spaces(text)


def assert_reorder_spaces(result: str, expected: str) -> bool:
    assert result == expected
    return True
