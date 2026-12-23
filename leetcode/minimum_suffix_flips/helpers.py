def run_min_flips(solution_class: type, target: str):
    implementation = solution_class()
    return implementation.min_flips(target)


def assert_min_flips(result: int, expected: int) -> bool:
    assert result == expected
    return True
