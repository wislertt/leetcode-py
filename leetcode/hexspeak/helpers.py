def run_to_hexspeak(solution_class: type, num: str):
    implementation = solution_class()
    return implementation.to_hexspeak(num)


def assert_to_hexspeak(result: str, expected: str) -> bool:
    assert result == expected
    return True
