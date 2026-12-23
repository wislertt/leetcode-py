def run_can_mouse_win(solution_class: type, grid: list[str], cat_jump: int, mouse_jump: int):
    implementation = solution_class()
    return implementation.can_mouse_win(grid, cat_jump, mouse_jump)


def assert_can_mouse_win(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
