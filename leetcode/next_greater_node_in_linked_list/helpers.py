from leetcode_py import ListNode


def run_next_larger_nodes(solution_class: type, head_list: list[int]):
    head = ListNode[int].from_list(head_list)
    implementation = solution_class()
    return implementation.next_larger_nodes(head)


def assert_next_larger_nodes(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
