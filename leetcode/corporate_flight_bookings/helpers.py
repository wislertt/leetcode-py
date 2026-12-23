def run_corp_flight_bookings(solution_class: type, bookings: list[list[int]], n: int):
    implementation = solution_class()
    return implementation.corp_flight_bookings(bookings, n)


def assert_corp_flight_bookings(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
