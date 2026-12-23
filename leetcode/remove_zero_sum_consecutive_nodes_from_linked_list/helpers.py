from leetcode_py import ListNode


def run_remove_zero_sum_sublists(solution_class: type, head_list: list[int]):
    head = ListNode[int].from_list(head_list)
    implementation = solution_class()
    result = implementation.remove_zero_sum_sublists(head)
    return result.to_list() if result else []


def assert_remove_zero_sum_sublists(
    result: list[int], head_list: list[int], expected_list: list[int]
) -> bool:
    prefix = 0
    seen = {0}
    for val in result:
        prefix += val
        assert prefix not in seen, f"zero-sum run left in {result}"
        seen.add(prefix)
    assert prefix == sum(expected_list)

    matched = 0
    kept_sum = 0
    original_sum = 0
    for val in head_list:
        if matched < len(result) and original_sum == kept_sum and val == result[matched]:
            matched += 1
            kept_sum += val
        original_sum += val
    assert matched == len(result), f"{result} is not reachable by zero-sum deletions"
    return True
