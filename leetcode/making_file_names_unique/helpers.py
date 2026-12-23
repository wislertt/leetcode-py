def run_get_folder_names(solution_class: type, names: list[str]):
    implementation = solution_class()
    return implementation.get_folder_names(names)


def assert_get_folder_names(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
