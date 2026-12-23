from threading import Thread
from time import monotonic


def run_fizz_buzz_multithreaded(
    solution_class: type, n: int, start_order: list[str]
) -> list[int | str]:
    printer = solution_class(n)
    tokens: list[int | str] = []

    def call(name: str) -> None:
        if name == "number":
            printer.number(tokens.append)
        else:
            getattr(printer, name)(lambda: tokens.append(name))

    # Daemon threads, so a deadlocked solution fails the test and does not hang it
    threads = [Thread(target=call, args=(name,), daemon=True) for name in start_order]
    for thread in threads:
        thread.start()
    deadline = monotonic() + 10
    for thread in threads:
        thread.join(max(0.0, deadline - monotonic()))
    assert not any(thread.is_alive() for thread in threads), "a thread never finished"
    return tokens


def assert_fizz_buzz_multithreaded(result: list[int | str], expected: list[int | str]) -> bool:
    assert result == expected
    return True
