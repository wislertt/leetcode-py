def run_rearrange_barcodes(solution_class: type, barcodes: list[int]):
    implementation = solution_class()
    return implementation.rearrange_barcodes(barcodes)


def assert_rearrange_barcodes(result: list[int], expected: list[int]) -> bool:
    # Any valid arrangement passes, so expected only fixes the barcodes and their counts
    assert sorted(result) == sorted(expected)
    assert all(result[i] != result[i + 1] for i in range(len(result) - 1))
    return True
