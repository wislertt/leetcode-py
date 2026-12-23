import pytest


def run_get_collision_times(solution_class: type, cars: list[list[int]]):
    implementation = solution_class()
    return implementation.get_collision_times(cars)


def assert_get_collision_times(result: list[float], expected: list[float]) -> bool:
    assert result == pytest.approx(expected, rel=0, abs=1e-5)
    return True
