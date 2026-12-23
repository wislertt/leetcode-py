def run_maximum_requests(solution_class: type, n: int, requests: list[list[int]]):
    implementation = solution_class()
    return implementation.maximum_requests(n, requests)


def assert_maximum_requests(result: int, expected: int) -> bool:
    assert result == expected
    return True
