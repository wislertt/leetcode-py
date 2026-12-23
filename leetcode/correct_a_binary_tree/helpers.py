from leetcode_py import TreeNode


def run_correct_binary_tree(
    solution_class: type, root_list: list[int | None], from_node: int, to_node: int
):
    root = TreeNode[int].from_list(root_list)
    assert root is not None
    nodes = [root]
    for node in nodes:
        nodes.extend(child for child in (node.left, node.right) if child is not None)
    by_val = {node.val: node for node in nodes}
    by_val[from_node].right = by_val[to_node]
    implementation = solution_class()
    return implementation.correct_binary_tree(root)


def assert_correct_binary_tree(
    result: TreeNode[int] | None, expected_list: list[int | None]
) -> bool:
    assert result is not None
    assert result.to_list() == expected_list
    return True
