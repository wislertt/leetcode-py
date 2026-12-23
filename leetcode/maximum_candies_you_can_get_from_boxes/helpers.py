def run_max_candies(
    solution_class: type,
    status: list[int],
    candies: list[int],
    keys: list[list[int]],
    contained_boxes: list[list[int]],
    initial_boxes: list[int],
):
    implementation = solution_class()
    return implementation.max_candies(status, candies, keys, contained_boxes, initial_boxes)


def assert_max_candies(result: int, expected: int) -> bool:
    assert result == expected
    return True
