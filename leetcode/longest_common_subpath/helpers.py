def run_longest_common_subpath(solution_class: type, n: int, paths: list[list[int]]):
    implementation = solution_class()
    return implementation.longest_common_subpath(n, paths)


def assert_longest_common_subpath(result: int, expected: int) -> bool:
    assert result == expected
    return True
