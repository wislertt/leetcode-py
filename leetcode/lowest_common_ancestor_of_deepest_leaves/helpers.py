from leetcode_py import TreeNode


def run_lca_deepest_leaves(solution_class: type, root_list: list[int | None]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    try:
        return implementation.lca_deepest_leaves(root)
    except RecursionError:
        # pytest compares the trees of all the recursive frames, which takes minutes
        raise AssertionError("recursion is too deep for this tree") from None


def assert_lca_deepest_leaves(
    result: TreeNode[int] | None, expected_list: list[int | None]
) -> bool:
    expected = TreeNode[int].from_list(expected_list)
    assert result == expected
    return True
