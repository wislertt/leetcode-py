def run_maximum_beauty(
    solution_class: type, flowers: list[int], new_flowers: int, target: int, full: int, partial: int
):
    implementation = solution_class()
    return implementation.maximum_beauty(flowers, new_flowers, target, full, partial)


def assert_maximum_beauty(result: int, expected: int) -> bool:
    assert result == expected
    return True
