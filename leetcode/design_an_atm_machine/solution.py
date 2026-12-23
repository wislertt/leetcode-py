class ATM:
    DENOMINATIONS: tuple[int, ...] = (20, 50, 100, 200, 500)

    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self.counts = [0] * len(self.DENOMINATIONS)

    # Time: O(1), five denominations
    # Space: O(1)
    def deposit(self, banknotes_count: list[int]) -> None:
        for i, count in enumerate(banknotes_count):
            self.counts[i] += count

    # Time: O(1), five denominations
    # Space: O(1)
    def withdraw(self, amount: int) -> list[int]:
        used = [0] * len(self.DENOMINATIONS)
        for i in reversed(range(len(self.DENOMINATIONS))):
            used[i] = min(self.counts[i], amount // self.DENOMINATIONS[i])
            amount -= used[i] * self.DENOMINATIONS[i]
        if amount:
            return [-1]
        for i, count in enumerate(used):
            self.counts[i] -= count
        return used
