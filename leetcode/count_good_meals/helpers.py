def run_count_pairs(solution_class: type, deliciousness: list[int]):
    implementation = solution_class()
    return implementation.count_pairs(deliciousness)


def assert_count_pairs(result: int, expected: int) -> bool:
    assert result == expected
    return True
