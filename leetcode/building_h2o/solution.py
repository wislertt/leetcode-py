from collections.abc import Callable
from threading import Barrier, Semaphore


class H2O:
    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self.hydrogen_slots = Semaphore(2)
        self.oxygen_slots = Semaphore(1)
        self.molecule = Barrier(3)

    # Time: O(1) per thread, excluding waiting
    # Space: O(1)
    def hydrogen(self, release_hydrogen: Callable[[], None]) -> None:
        with self.hydrogen_slots:
            self.molecule.wait()
            # Holding the slot until after the bond keeps the next molecule out
            release_hydrogen()

    # Time: O(1) per thread, excluding waiting
    # Space: O(1)
    def oxygen(self, release_oxygen: Callable[[], None]) -> None:
        with self.oxygen_slots:
            self.molecule.wait()
            release_oxygen()
