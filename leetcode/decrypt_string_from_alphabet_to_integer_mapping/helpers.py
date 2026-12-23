def run_freq_alphabets(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.freq_alphabets(s)


def assert_freq_alphabets(result: str, expected: str) -> bool:
    assert result == expected
    return True
