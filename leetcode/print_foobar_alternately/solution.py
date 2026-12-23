from collections.abc import Callable
from threading import Semaphore


class FooBar:
    # Time: O(1)
    # Space: O(1)
    def __init__(self, n: int) -> None:
        self.n = n
        self.foo_turn = Semaphore(1)
        self.bar_turn = Semaphore(0)

    # Time: O(n)
    # Space: O(1)
    def foo(self, print_foo: Callable[[], None]) -> None:
        for _ in range(self.n):
            self.foo_turn.acquire()
            print_foo()
            self.bar_turn.release()

    # Time: O(n)
    # Space: O(1)
    def bar(self, print_bar: Callable[[], None]) -> None:
        for _ in range(self.n):
            self.bar_turn.acquire()
            print_bar()
            self.foo_turn.release()
