from typing import Any


def run_tree_ancestor(solution_class: type, operations: list[str], inputs: list[list[Any]]):
    tree = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "TreeAncestor":
            tree = solution_class(*args)
            results.append(None)
        elif op == "getKthAncestor" and tree is not None:
            results.append(tree.get_kth_ancestor(*args))
    return results, tree


def assert_tree_ancestor(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
