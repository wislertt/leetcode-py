def run_concatenated_binary(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.concatenated_binary(n)


def assert_concatenated_binary(result: int, expected: int) -> bool:
    assert result == expected
    return True
