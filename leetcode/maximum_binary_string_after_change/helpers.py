def run_maximum_binary_string(solution_class: type, binary: str):
    implementation = solution_class()
    return implementation.maximum_binary_string(binary)


def assert_maximum_binary_string(result: str, expected: str) -> bool:
    assert result == expected
    return True
