def run_minimum_teachings(
    solution_class: type, n: int, languages: list[list[int]], friendships: list[list[int]]
):
    implementation = solution_class()
    return implementation.minimum_teachings(n, languages, friendships)


def assert_minimum_teachings(result: int, expected: int) -> bool:
    assert result == expected
    return True
