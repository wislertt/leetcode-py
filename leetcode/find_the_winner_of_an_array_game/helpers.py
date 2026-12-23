def run_get_winner(solution_class: type, arr: list[int], k: int):
    implementation = solution_class()
    return implementation.get_winner(arr, k)


def assert_get_winner(result: int, expected: int) -> bool:
    assert result == expected
    return True
