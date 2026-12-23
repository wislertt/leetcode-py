from leetcode_py import TreeNode


def find_by_val(root: TreeNode[int], val: int) -> TreeNode[int]:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.val == val:
            return node
        stack.extend(child for child in (node.left, node.right) if child is not None)
    raise ValueError(f"no node with value {val}")


def run_find_nearest_right_node(solution_class: type, root_list: list[int | None], u_val: int):
    root = TreeNode[int].from_list(root_list)
    assert root is not None
    u = find_by_val(root, u_val)
    implementation = solution_class()
    return implementation.find_nearest_right_node(root, u), root


def assert_find_nearest_right_node(
    result: tuple[TreeNode[int] | None, TreeNode[int]], expected: int | None
) -> bool:
    node, root = result
    if expected is None:
        assert node is None
    else:
        assert node is find_by_val(root, expected)
    return True
