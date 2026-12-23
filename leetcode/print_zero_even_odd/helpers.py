from threading import Thread
from time import monotonic


def run_print_zero_even_odd(
    solution_class: type, n: int, start_order: list[str]
) -> list[tuple[str, int]]:
    printer = solution_class(n)
    events: list[tuple[str, int]] = []

    def call(name: str) -> None:
        getattr(printer, name)(lambda number: events.append((name, number)))

    # Daemon threads, so a deadlocked solution fails the test and does not hang it
    threads = [Thread(target=call, args=(name,), daemon=True) for name in start_order]
    for thread in threads:
        thread.start()
    deadline = monotonic() + 10
    for thread in threads:
        thread.join(max(0.0, deadline - monotonic()))
    assert not any(thread.is_alive() for thread in threads), "a thread never finished"
    return events


def assert_print_zero_even_odd(result: list[tuple[str, int]], expected: str) -> bool:
    assert "".join(str(number) for _, number in result) == expected
    for name, number in result:
        parity = "odd" if number % 2 else "even"
        owner = "zero" if number == 0 else parity
        assert name == owner, f"{name}() printed {number}"
    return True
