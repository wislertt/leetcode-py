def run_find_smallest_region(
    solution_class: type, regions: list[list[str]], region1: str, region2: str
):
    implementation = solution_class()
    return implementation.find_smallest_region(regions, region1, region2)


def assert_find_smallest_region(result: str, expected: str) -> bool:
    assert result == expected
    return True
