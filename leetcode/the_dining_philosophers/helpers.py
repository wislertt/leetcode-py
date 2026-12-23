from functools import partial
from threading import Thread
from time import monotonic, sleep


def run_dining_philosophers(solution_class: type, n: int):
    table = solution_class()
    trace: list[list[int]] = []

    def act(philosopher: int, fork: int, operation: int) -> None:
        sleep(0)
        trace.append([philosopher, fork, operation])

    threads: list[Thread] = []
    for _ in range(n):
        for p in range(5):
            args = (
                p,
                partial(act, p, 1, 1),
                partial(act, p, 2, 1),
                partial(act, p, 0, 3),
                partial(act, p, 1, 2),
                partial(act, p, 2, 2),
            )
            threads.append(Thread(target=table.wants_to_eat, args=args, daemon=True))
    for thread in threads:
        thread.start()
    deadline = monotonic() + 10
    for thread in threads:
        thread.join(max(0.0, deadline - monotonic()))
    assert not any(thread.is_alive() for thread in threads), "Deadlock: some threads never finished"
    return trace


def assert_dining_philosophers(result: list[list[int]], expected: int) -> bool:
    assert len(result) == expected
    holder: list[int | None] = [None] * 5
    ate = [False] * 5
    meals = [0] * 5
    for p, side, operation in result:
        forks = ((p + 1) % 5, p)  # left, right
        if operation == 3:
            assert not ate[p], f"Philosopher {p} ate twice with one pick"
            assert all(holder[f] == p for f in forks), f"Philosopher {p} ate without both forks"
            ate[p] = True
            meals[p] += 1
            continue
        fork = forks[side - 1]
        if operation == 1:
            assert holder[fork] is None, f"Philosopher {p} picked a fork in use"
            holder[fork] = p
        else:
            assert holder[fork] == p, f"Philosopher {p} put a fork they do not hold"
            assert ate[p], f"Philosopher {p} put a fork before eating"
            holder[fork] = None
            if all(holder[f] != p for f in forks):
                ate[p] = False
    assert holder == [None] * 5
    assert meals == [expected // 25] * 5
    return True
