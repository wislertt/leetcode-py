def run_capitalize_title(solution_class: type, title: str):
    implementation = solution_class()
    return implementation.capitalize_title(title)


def assert_capitalize_title(result: str, expected: str) -> bool:
    assert result == expected
    return True
