from collections.abc import Callable
from threading import Lock


class DiningPhilosophers:
    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self.forks = tuple(Lock() for _ in range(5))

    # Time: O(1) per meal, excluding waiting
    # Space: O(1)
    def wants_to_eat(
        self,
        philosopher: int,
        pick_left_fork: Callable[[], None],
        pick_right_fork: Callable[[], None],
        eat: Callable[[], None],
        put_left_fork: Callable[[], None],
        put_right_fork: Callable[[], None],
    ) -> None:
        # One global lock order makes a cycle of waiting philosophers impossible
        first, second = sorted((philosopher, (philosopher + 1) % 5))
        with self.forks[first], self.forks[second]:
            pick_left_fork()
            pick_right_fork()
            eat()
            put_left_fork()
            put_right_fork()
