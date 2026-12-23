def run_ways(solution_class: type, pizza: list[str], k: int):
    implementation = solution_class()
    return implementation.ways(pizza, k)


def assert_ways(result: int, expected: int) -> bool:
    assert result == expected
    return True
