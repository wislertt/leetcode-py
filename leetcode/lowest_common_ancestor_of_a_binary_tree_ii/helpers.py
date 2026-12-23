from leetcode_py import TreeNode


def find_or_detached(root: TreeNode[int], val: int) -> TreeNode[int]:
    # Iterative, because a chain of 10^4 nodes exceeds the recursion limit
    stack = [root]
    while stack:
        node = stack.pop()
        if node.val == val:
            return node
        stack.extend([child for child in (node.left, node.right) if child])
    return TreeNode(val)


def run_lowest_common_ancestor(
    solution_class: type, root_list: list[int | None], p_val: int, q_val: int
):
    root = TreeNode[int].from_list(root_list)
    assert root is not None
    p = find_or_detached(root, p_val)
    q = find_or_detached(root, q_val)
    implementation = solution_class()
    return implementation.lowest_common_ancestor(root, p, q)


def assert_lowest_common_ancestor(result: TreeNode[int] | None, expected_val: int | None) -> bool:
    actual = None if result is None else result.val
    assert actual == expected_val
    return True
