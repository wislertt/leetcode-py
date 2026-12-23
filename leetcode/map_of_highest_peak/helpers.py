def run_highest_peak(solution_class: type, is_water: list[list[int]]):
    implementation = solution_class()
    return implementation.highest_peak(is_water)


def assert_highest_peak(
    result: list[list[int]], is_water: list[list[int]], expected: list[list[int]]
) -> bool:
    assert len(result) == len(is_water)
    for i, row in enumerate(result):
        assert len(row) == len(is_water[i])
        for j, height in enumerate(row):
            assert height >= 0
            assert not is_water[i][j] or height == 0
            assert i == 0 or abs(height - result[i - 1][j]) <= 1
            assert j == 0 or abs(height - row[j - 1]) <= 1
    assert max(map(max, result)) == max(map(max, expected))
    return True
