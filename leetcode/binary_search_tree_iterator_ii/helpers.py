from leetcode_py import TreeNode


def run_binary_search_tree_iterator_ii(
    solution_class: type, root_list: list[int | None], operations: list[str]
):
    root = TreeNode[int].from_list(root_list)
    iterator = solution_class(root)
    results: list[int | bool | None] = [None]
    for op in operations:
        if op == "next":
            results.append(iterator.next())
        elif op == "has_next":
            results.append(iterator.has_next())
        elif op == "prev":
            results.append(iterator.prev())
        elif op == "has_prev":
            results.append(iterator.has_prev())
    return results, iterator


def assert_binary_search_tree_iterator_ii(
    result: list[int | bool | None], expected: list[int | bool | None]
) -> bool:
    assert result == expected
    return True
