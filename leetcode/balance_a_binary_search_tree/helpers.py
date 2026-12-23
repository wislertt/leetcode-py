from leetcode_py import TreeNode


def _inorder(root: TreeNode[int] | None) -> list[int]:
    values: list[int] = []
    stack: list[TreeNode[int]] = []
    node = root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        values.append(node.val)
        node = node.right
    return values


def _is_balanced(root: TreeNode[int]) -> bool:
    order = [root]
    for node in order:
        order.extend(child for child in (node.left, node.right) if child is not None)
    heights: dict[int, int] = {}
    for node in reversed(order):
        left = 0 if node.left is None else heights[id(node.left)]
        right = 0 if node.right is None else heights[id(node.right)]
        if abs(left - right) > 1:
            return False
        heights[id(node)] = 1 + max(left, right)
    return True


def run_balance_bst(solution_class: type, root_list: list[int | None]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.balance_bst(root)


def assert_balance_bst(result: TreeNode[int] | None, expected_list: list[int | None]) -> bool:
    assert result is not None
    assert _inorder(result) == _inorder(TreeNode[int].from_list(expected_list))
    assert _is_balanced(result)
    return True
