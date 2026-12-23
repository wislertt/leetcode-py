from leetcode_py import TreeNode


def run_bst_from_preorder(solution_class: type, preorder: list[int]):
    implementation = solution_class()
    return implementation.bst_from_preorder(preorder)


def assert_bst_from_preorder(result: TreeNode[int] | None, expected_list: list[int | None]) -> bool:
    expected = TreeNode[int].from_list(expected_list)
    assert result == expected
    return True
