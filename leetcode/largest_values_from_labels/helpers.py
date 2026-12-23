def run_largest_vals_from_labels(
    solution_class: type, values: list[int], labels: list[int], num_wanted: int, use_limit: int
):
    implementation = solution_class()
    return implementation.largest_vals_from_labels(values, labels, num_wanted, use_limit)


def assert_largest_vals_from_labels(result: int, expected: int) -> bool:
    assert result == expected
    return True
