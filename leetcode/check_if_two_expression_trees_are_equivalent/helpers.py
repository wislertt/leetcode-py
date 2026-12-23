from leetcode_py import TreeNode


def run_check_equivalence(
    solution_class: type, root1_list: list[str | None], root2_list: list[str | None]
):
    root1 = TreeNode[str].from_list(root1_list)
    root2 = TreeNode[str].from_list(root2_list)
    implementation = solution_class()
    return implementation.check_equivalence(root1, root2)


def assert_check_equivalence(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
