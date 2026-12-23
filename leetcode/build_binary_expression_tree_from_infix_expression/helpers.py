from fractions import Fraction
from operator import add, mul, sub, truediv

from leetcode_py import TreeNode


def _evaluate(node: TreeNode[str], inorder: list[str]) -> Fraction:
    """Collect the in-order tokens, and return the value with one stand-in per operand."""
    if node.left is None and node.right is None:
        assert node.val in "0123456789" and len(node.val) == 1
        # Trees that agree only for the given digits must not pass, so each position gets its own
        stand_in = Fraction(pow(1_000_003, len(inorder) + 1, 2**61 - 1))
        inorder.append(node.val)
        return stand_in
    assert node.left is not None and node.right is not None
    operations = {"+": add, "-": sub, "*": mul, "/": truediv}
    assert node.val in operations
    left = _evaluate(node.left, inorder)
    inorder.append(node.val)
    right = _evaluate(node.right, inorder)
    return operations[node.val](left, right)


def run_exp_tree(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.exp_tree(s)


def assert_exp_tree(result: TreeNode[str] | None, expected_list: list[str | None]) -> bool:
    assert result is not None
    expected = TreeNode[str].from_list(expected_list)
    assert expected is not None
    result_inorder: list[str] = []
    expected_inorder: list[str] = []
    result_value = _evaluate(result, result_inorder)
    expected_value = _evaluate(expected, expected_inorder)
    assert result_inorder == expected_inorder
    assert result_value == expected_value
    return True
