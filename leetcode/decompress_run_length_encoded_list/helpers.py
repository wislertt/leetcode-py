def run_decompress_rle_list(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.decompress_rle_list(nums)


def assert_decompress_rle_list(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
