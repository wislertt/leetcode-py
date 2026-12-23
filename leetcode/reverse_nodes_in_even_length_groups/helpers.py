from leetcode_py import ListNode


def run_reverse_even_length_groups(solution_class: type, head_vals: list[int]):
    head = ListNode.from_list(head_vals)
    implementation = solution_class()
    return implementation.reverse_even_length_groups(head)


def assert_reverse_even_length_groups(
    result: ListNode[int] | None, expected_vals: list[int]
) -> bool:
    assert result is not None
    assert result.to_list(max_length=len(expected_vals) + 1) == expected_vals
    return True
