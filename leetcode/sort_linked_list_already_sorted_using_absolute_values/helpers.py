from leetcode_py import ListNode


def run_sort_linked_list(solution_class: type, head_list: list[int]):
    head = ListNode[int].from_list(head_list)
    implementation = solution_class()
    return implementation.sort_linked_list(head)


def assert_sort_linked_list(result: ListNode[int] | None, expected_list: list[int]) -> bool:
    values = [] if result is None else result.to_list(max_length=100_001)
    assert values == expected_list
    return True
