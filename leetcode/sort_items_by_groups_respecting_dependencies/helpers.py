def run_sort_items(
    solution_class: type, n: int, m: int, group: list[int], before_items: list[list[int]]
):
    implementation = solution_class()
    return implementation.sort_items(n, m, group, before_items)


def assert_sort_items(
    result: list[int], expected: list[int], group: list[int], before_items: list[list[int]]
) -> bool:
    if not expected:
        assert result == []
        return True
    assert sorted(result) == list(range(len(group)))
    position = [0] * len(result)
    for index, item in enumerate(result):
        position[item] = index
    for item, previous in enumerate(before_items):
        assert all(position[other] < position[item] for other in previous)
    order = [group[item] for item in result]
    starts = [g for i, g in enumerate(order) if g != -1 and (i == 0 or order[i - 1] != g)]
    assert len(starts) == len(set(starts))
    return True
