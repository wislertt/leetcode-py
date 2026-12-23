from functools import partial
from threading import Thread
from time import monotonic, sleep


def run_h2o(solution_class: type, water: str):
    h2o = solution_class()
    bonded: list[str] = []

    def bond(atom: str, delay: float) -> None:
        sleep(delay)
        bonded.append(atom)

    threads: list[Thread] = []
    for i, atom in enumerate(water):
        method = h2o.hydrogen if atom == "H" else h2o.oxygen
        release = partial(bond, atom, i % 3 * 0.001)
        threads.append(Thread(target=method, args=(release,), daemon=True))
    for thread in threads:
        thread.start()
    deadline = monotonic() + 5
    for thread in threads:
        thread.join(max(0.0, deadline - monotonic()))
    assert not any(thread.is_alive() for thread in threads), "Deadlock: some threads never finished"
    return "".join(bonded)


def assert_h2o(result: str, expected: str) -> bool:
    assert len(result) == len(expected)
    for i in range(0, len(expected), 3):
        assert sorted(result[i : i + 3]) == sorted(expected[i : i + 3])
    return True
