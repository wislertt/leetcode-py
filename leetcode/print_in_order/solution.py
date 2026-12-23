from collections.abc import Callable
from threading import Event


class Foo:
    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self.first_done = Event()
        self.second_done = Event()

    # Time: O(1)
    # Space: O(1)
    def first(self, print_first: Callable[[], None]) -> None:
        print_first()
        self.first_done.set()

    # Time: O(1), excluding the wait for first
    # Space: O(1)
    def second(self, print_second: Callable[[], None]) -> None:
        self.first_done.wait()
        print_second()
        self.second_done.set()

    # Time: O(1), excluding the wait for second
    # Space: O(1)
    def third(self, print_third: Callable[[], None]) -> None:
        self.second_done.wait()
        print_third()
