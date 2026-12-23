from leetcode_py import TreeNode


def run_sum_even_grandparent(solution_class: type, root_list: list[int | None]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.sum_even_grandparent(root)


def assert_sum_even_grandparent(result: int, expected: int) -> bool:
    assert result == expected
    return True
