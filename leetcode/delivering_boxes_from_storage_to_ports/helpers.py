def run_box_delivering(
    solution_class: type, boxes: list[list[int]], ports_count: int, max_boxes: int, max_weight: int
):
    implementation = solution_class()
    return implementation.box_delivering(boxes, ports_count, max_boxes, max_weight)


def assert_box_delivering(result: int, expected: int) -> bool:
    assert result == expected
    return True
