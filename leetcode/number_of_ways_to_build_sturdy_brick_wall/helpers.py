def run_build_wall(solution_class: type, height: int, width: int, bricks: list[int]):
    implementation = solution_class()
    return implementation.build_wall(height, width, bricks)


def assert_build_wall(result: int, expected: int) -> bool:
    assert result == expected
    return True
