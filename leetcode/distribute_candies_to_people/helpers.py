def run_distribute_candies(solution_class: type, candies: int, num_people: int):
    implementation = solution_class()
    return implementation.distribute_candies(candies, num_people)


def assert_distribute_candies(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
