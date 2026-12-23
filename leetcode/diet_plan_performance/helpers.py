def run_diet_plan_performance(
    solution_class: type, calories: list[int], k: int, lower: int, upper: int
):
    implementation = solution_class()
    return implementation.diet_plan_performance(calories, k, lower, upper)


def assert_diet_plan_performance(result: int, expected: int) -> bool:
    assert result == expected
    return True
