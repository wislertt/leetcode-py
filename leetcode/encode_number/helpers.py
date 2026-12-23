def run_encode(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.encode(num)


def assert_encode(result: str, expected: str) -> bool:
    assert result == expected
    return True
