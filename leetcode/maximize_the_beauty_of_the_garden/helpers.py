def run_maximum_beauty(solution_class: type, flowers: list[int]):
    implementation = solution_class()
    return implementation.maximum_beauty(flowers)


def assert_maximum_beauty(result: int, expected: int) -> bool:
    assert result == expected
    return True
