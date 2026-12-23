def run_ways_to_buy_pens_pencils(solution_class: type, total: int, cost1: int, cost2: int):
    implementation = solution_class()
    return implementation.ways_to_buy_pens_pencils(total, cost1, cost2)


def assert_ways_to_buy_pens_pencils(result: int, expected: int) -> bool:
    assert result == expected
    return True
