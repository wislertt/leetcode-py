def run_minimum_buckets(solution_class: type, hamsters: str):
    implementation = solution_class()
    return implementation.minimum_buckets(hamsters)


def assert_minimum_buckets(result: int, expected: int) -> bool:
    assert result == expected
    return True
