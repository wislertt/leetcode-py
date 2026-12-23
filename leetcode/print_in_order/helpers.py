import threading
import time
from collections.abc import Callable
from typing import Any


def run_print_in_order(solution_class: type, nums: list[int], start_gap: float, print_delay: float):
    foo: Any = solution_class()
    printed: list[str] = []

    def print_word(word: str) -> None:
        time.sleep(print_delay)
        printed.append(word)

    calls: dict[int, Callable[[], None]] = {
        1: lambda: foo.first(lambda: print_word("first")),
        2: lambda: foo.second(lambda: print_word("second")),
        3: lambda: foo.third(lambda: print_word("third")),
    }
    threads = [threading.Thread(target=calls[num], daemon=True) for num in nums]
    for thread in threads:
        thread.start()
        time.sleep(start_gap)
    deadline = time.monotonic() + 5
    for thread in threads:
        thread.join(timeout=max(0.0, deadline - time.monotonic()))
    assert not any(thread.is_alive() for thread in threads), "a thread is still blocked"
    return "".join(printed)


def assert_print_in_order(result: str, expected: str) -> bool:
    assert result == expected
    return True
