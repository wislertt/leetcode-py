from leetcode_py import TreeNode


def index_by_value(root: TreeNode[int]) -> dict[int, TreeNode[int]]:
    # Iterative, because a chain of 10^4 nodes exceeds the recursion limit
    found: dict[int, TreeNode[int]] = {}
    stack = [root]
    while stack:
        node = stack.pop()
        found[node.val] = node
        stack.extend([child for child in (node.left, node.right) if child])
    return found


def run_lowest_common_ancestor(
    solution_class: type, root_list: list[int | None], node_vals: list[int]
):
    root = TreeNode[int].from_list(root_list)
    assert root is not None
    found = index_by_value(root)
    implementation = solution_class()
    return implementation.lowest_common_ancestor(root, [found[val] for val in node_vals])


def assert_lowest_common_ancestor(result: TreeNode[int], expected_val: int) -> bool:
    assert result.val == expected_val
    return True
