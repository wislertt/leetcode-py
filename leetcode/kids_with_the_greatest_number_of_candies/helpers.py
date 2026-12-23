def run_kids_with_candies(solution_class: type, candies: list[int], extra_candies: int):
    implementation = solution_class()
    return implementation.kids_with_candies(candies, extra_candies)


def assert_kids_with_candies(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
