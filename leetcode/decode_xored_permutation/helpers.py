def run_decode(solution_class: type, encoded: list[int]):
    implementation = solution_class()
    return implementation.decode(encoded)


def assert_decode(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
