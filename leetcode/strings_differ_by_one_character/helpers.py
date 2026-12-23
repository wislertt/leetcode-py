def run_differ_by_one(solution_class: type, dict: list[str]):
    implementation = solution_class()
    return implementation.differ_by_one(dict)


def assert_differ_by_one(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
