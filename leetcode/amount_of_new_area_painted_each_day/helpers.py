def run_amount_painted(solution_class: type, paint: list[list[int]]):
    implementation = solution_class()
    return implementation.amount_painted(paint)


def assert_amount_painted(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
