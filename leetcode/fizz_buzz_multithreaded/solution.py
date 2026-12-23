from collections.abc import Callable
from threading import Semaphore


class FizzBuzz:
    # Time: O(1)
    # Space: O(1)
    def __init__(self, n: int) -> None:
        self.n = n
        self.fizz_turn = Semaphore(0)
        self.buzz_turn = Semaphore(0)
        self.fizzbuzz_turn = Semaphore(0)
        self.number_turn = Semaphore(0)

    # Time: O(n)
    # Space: O(1)
    def fizz(self, print_fizz: Callable[[], None]) -> None:
        for _ in range(self.n // 3 - self.n // 15):
            self.fizz_turn.acquire()
            print_fizz()
            self.number_turn.release()

    # Time: O(n)
    # Space: O(1)
    def buzz(self, print_buzz: Callable[[], None]) -> None:
        for _ in range(self.n // 5 - self.n // 15):
            self.buzz_turn.acquire()
            print_buzz()
            self.number_turn.release()

    # Time: O(n)
    # Space: O(1)
    def fizzbuzz(self, print_fizz_buzz: Callable[[], None]) -> None:
        for _ in range(self.n // 15):
            self.fizzbuzz_turn.acquire()
            print_fizz_buzz()
            self.number_turn.release()

    # Time: O(n)
    # Space: O(1)
    def number(self, print_number: Callable[[int], None]) -> None:
        for i in range(1, self.n + 1):
            if i % 15 == 0:
                turn = self.fizzbuzz_turn
            elif i % 3 == 0:
                turn = self.fizz_turn
            elif i % 5 == 0:
                turn = self.buzz_turn
            else:
                print_number(i)
                continue
            turn.release()
            self.number_turn.acquire()
