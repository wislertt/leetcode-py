from leetcode_py import ListNode


def run_get_decimal_value(solution_class: type, head_list: list[int]):
    head = ListNode[int].from_list(head_list)
    implementation = solution_class()
    return implementation.get_decimal_value(head)


def assert_get_decimal_value(result: int, expected: int) -> bool:
    assert result == expected
    return True
