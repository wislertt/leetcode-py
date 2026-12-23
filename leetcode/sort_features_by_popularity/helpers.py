def run_sort_features(solution_class: type, features: list[str], responses: list[str]):
    implementation = solution_class()
    return implementation.sort_features(features, responses)


def assert_sort_features(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
