def run_filter_restaurants(
    solution_class: type,
    restaurants: list[list[int]],
    vegan_friendly: int,
    max_price: int,
    max_distance: int,
):
    implementation = solution_class()
    return implementation.filter_restaurants(restaurants, vegan_friendly, max_price, max_distance)


def assert_filter_restaurants(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
