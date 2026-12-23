def run_delete_duplicate_folder(solution_class: type, paths: list[list[str]]):
    implementation = solution_class()
    return implementation.delete_duplicate_folder(paths)


def assert_delete_duplicate_folder(result: list[list[str]], expected: list[list[str]]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
