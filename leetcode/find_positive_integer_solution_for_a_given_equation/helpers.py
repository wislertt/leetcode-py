from .solution import CustomFunction


# Only ids 1 and 2 are given by the statement, the rest are stand-ins
class _HiddenFunction(CustomFunction):
    def __init__(self, function_id: int) -> None:
        self._function_id = function_id

    def f(self, x: int, y: int) -> int:
        match self._function_id:
            case 1:
                return x + y
            case 2:
                return x * y
            case 3:
                return x * x + y
            case 4:
                return x + y * y
            case 5:
                return x * x + y * y
            case 6:
                return (x + y) * (x + y)
            case 7:
                return x**3 + y**3
            case 8:
                return x * y + x + y
            case 9:
                return 2 * x + 3 * y
            case _:
                raise ValueError(f"unknown function_id: {self._function_id}")


def run_find_solution(solution_class: type, function_id: int, z: int):
    implementation = solution_class()
    return implementation.find_solution(_HiddenFunction(function_id), z)


def assert_find_solution(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
