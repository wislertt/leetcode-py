def run_num_splits(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.num_splits(s)


def assert_num_splits(result: int, expected: int) -> bool:
    assert result == expected
    return True
