def run_count_routes(
    solution_class: type, locations: list[int], start: int, finish: int, fuel: int
):
    implementation = solution_class()
    return implementation.count_routes(locations, start, finish, fuel)


def assert_count_routes(result: int, expected: int) -> bool:
    assert result == expected
    return True
