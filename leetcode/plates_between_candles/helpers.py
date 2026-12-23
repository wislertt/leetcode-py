def run_plates_between_candles(solution_class: type, s: str, queries: list[list[int]]):
    implementation = solution_class()
    return implementation.plates_between_candles(s, queries)


def assert_plates_between_candles(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
