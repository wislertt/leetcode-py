def run_max_freq(solution_class: type, s: str, max_letters: int, min_size: int, max_size: int):
    implementation = solution_class()
    return implementation.max_freq(s, max_letters, min_size, max_size)


def assert_max_freq(result: int, expected: int) -> bool:
    assert result == expected
    return True
