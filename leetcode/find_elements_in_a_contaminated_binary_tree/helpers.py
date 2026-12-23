from leetcode_py import TreeNode


def run_find_elements(solution_class: type, root_list: list[int | None], targets: list[int]):
    root = TreeNode[int].from_list(root_list)
    finder = solution_class(root)
    results = [finder.find(target) for target in targets]
    return results, finder


def assert_find_elements(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
