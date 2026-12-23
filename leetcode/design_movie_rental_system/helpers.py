def run_movie_renting_system(solution_class: type, operations: list[str], inputs: list[list]):
    system = None
    results: list[list[int] | list[list[int]] | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "MovieRentingSystem":
            system = solution_class(*args)
            results.append(None)
        elif op == "search" and system is not None:
            results.append(system.search(*args))
        elif op == "rent" and system is not None:
            system.rent(*args)
            results.append(None)
        elif op == "drop" and system is not None:
            system.drop(*args)
            results.append(None)
        elif op == "report" and system is not None:
            results.append(system.report())
    return results, system


def assert_movie_renting_system(
    result: list[list[int] | list[list[int]] | None],
    expected: list[list[int] | list[list[int]] | None],
) -> bool:
    assert result == expected
    return True
