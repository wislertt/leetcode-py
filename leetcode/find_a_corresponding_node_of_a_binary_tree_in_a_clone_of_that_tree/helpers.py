from leetcode_py import TreeNode


def find_by_val(root: TreeNode[int], val: int) -> TreeNode[int]:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.val == val:
            return node
        stack.extend(child for child in (node.left, node.right) if child is not None)
    raise ValueError(f"no node with value {val}")


def run_get_target_copy(solution_class: type, tree_list: list[int | None], target_val: int):
    original = TreeNode[int].from_list(tree_list)
    cloned = TreeNode[int].from_list(tree_list)
    assert original is not None and cloned is not None
    target = find_by_val(original, target_val)
    implementation = solution_class()
    return implementation.get_target_copy(original, cloned, target), cloned


def assert_get_target_copy(
    result: tuple[TreeNode[int] | None, TreeNode[int]], expected: int
) -> bool:
    node, cloned = result
    assert node is find_by_val(cloned, expected)
    return True
