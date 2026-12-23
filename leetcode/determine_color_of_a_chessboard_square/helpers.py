def run_square_is_white(solution_class: type, coordinates: str):
    implementation = solution_class()
    return implementation.square_is_white(coordinates)


def assert_square_is_white(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
