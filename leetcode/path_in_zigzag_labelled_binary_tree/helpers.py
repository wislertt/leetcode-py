def run_path_in_zig_zag_tree(solution_class: type, label: int):
    implementation = solution_class()
    return implementation.path_in_zig_zag_tree(label)


def assert_path_in_zig_zag_tree(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
