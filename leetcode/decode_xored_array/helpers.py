def run_decode(solution_class: type, encoded: list[int], first: int):
    implementation = solution_class()
    return implementation.decode(encoded, first)


def assert_decode(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
