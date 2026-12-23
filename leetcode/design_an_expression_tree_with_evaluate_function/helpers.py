def run_build_tree(solution_class: type, postfix: list[str]):
    implementation = solution_class()
    return implementation.build_tree(postfix).evaluate()


def assert_build_tree(result: int, expected: int) -> bool:
    assert result == expected
    return True
