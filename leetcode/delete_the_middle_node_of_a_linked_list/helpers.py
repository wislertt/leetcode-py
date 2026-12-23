from leetcode_py import ListNode


def run_delete_middle(solution_class: type, head_list: list[int]):
    head = ListNode[int].from_list(head_list)
    implementation = solution_class()
    result = implementation.delete_middle(head)
    return result.to_list(max_length=100_000) if result else []


def assert_delete_middle(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
