def run_chalk_replacer(solution_class: type, chalk: list[int], k: int):
    implementation = solution_class()
    return implementation.chalk_replacer(chalk, k)


def assert_chalk_replacer(result: int, expected: int) -> bool:
    assert result == expected
    return True
