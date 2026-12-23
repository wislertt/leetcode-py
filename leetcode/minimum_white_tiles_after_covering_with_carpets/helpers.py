def run_minimum_white_tiles(solution_class: type, floor: str, num_carpets: int, carpet_len: int):
    implementation = solution_class()
    return implementation.minimum_white_tiles(floor, num_carpets, carpet_len)


def assert_minimum_white_tiles(result: int, expected: int) -> bool:
    assert result == expected
    return True
