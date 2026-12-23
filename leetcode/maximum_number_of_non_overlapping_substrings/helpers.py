def run_max_num_of_substrings(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.max_num_of_substrings(s)


def assert_max_num_of_substrings(result: list[str], expected: list[str]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
