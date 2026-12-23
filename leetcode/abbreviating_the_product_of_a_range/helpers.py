def run_abbreviate_product(solution_class: type, left: int, right: int):
    implementation = solution_class()
    return implementation.abbreviate_product(left, right)


def assert_abbreviate_product(result: str, expected: str) -> bool:
    assert result == expected
    return True
