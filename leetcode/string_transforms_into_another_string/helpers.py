def run_can_convert(solution_class: type, str1: str, str2: str):
    implementation = solution_class()
    return implementation.can_convert(str1, str2)


def assert_can_convert(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
