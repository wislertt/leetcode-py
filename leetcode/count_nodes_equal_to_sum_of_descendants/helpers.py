def run_equal_to_descendants(solution_class: type, root_list: list[int | None]):
    from leetcode_py import TreeNode

    root = TreeNode.from_list(root_list)
    implementation = solution_class()
    return implementation.equal_to_descendants(root)


def assert_equal_to_descendants(result: int, expected: int) -> bool:
    assert result == expected
    return True
