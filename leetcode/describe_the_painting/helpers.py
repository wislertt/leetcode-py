def run_split_painting(solution_class: type, segments: list[list[int]]):
    implementation = solution_class()
    return implementation.split_painting(segments)


def assert_split_painting(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
