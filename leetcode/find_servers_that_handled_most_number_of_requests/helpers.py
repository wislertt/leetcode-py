def run_busiest_servers(solution_class: type, k: int, arrival: list[int], load: list[int]):
    implementation = solution_class()
    return implementation.busiest_servers(k, arrival, load)


def assert_busiest_servers(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
