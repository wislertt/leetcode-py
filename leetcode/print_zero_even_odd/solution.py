from collections.abc import Callable
from threading import Semaphore


class ZeroEvenOdd:
    # Time: O(1)
    # Space: O(1)
    def __init__(self, n: int) -> None:
        self.n = n
        self.zero_turn = Semaphore(1)
        self.even_turn = Semaphore(0)
        self.odd_turn = Semaphore(0)

    # Time: O(n)
    # Space: O(1)
    def zero(self, print_number: Callable[[int], None]) -> None:
        for upcoming in range(1, self.n + 1):
            self.zero_turn.acquire()
            print_number(0)
            (self.odd_turn if upcoming % 2 else self.even_turn).release()

    # Time: O(n)
    # Space: O(1)
    def even(self, print_number: Callable[[int], None]) -> None:
        for number in range(2, self.n + 1, 2):
            self.even_turn.acquire()
            print_number(number)
            self.zero_turn.release()

    # Time: O(n)
    # Space: O(1)
    def odd(self, print_number: Callable[[int], None]) -> None:
        for number in range(1, self.n + 1, 2):
            self.odd_turn.acquire()
            print_number(number)
            self.zero_turn.release()
