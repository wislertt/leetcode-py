def run_num_smaller_by_frequency(solution_class: type, queries: list[str], words: list[str]):
    implementation = solution_class()
    return implementation.num_smaller_by_frequency(queries, words)


def assert_num_smaller_by_frequency(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
