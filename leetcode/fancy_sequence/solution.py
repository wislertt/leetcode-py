class Fancy:
    MOD = 1_000_000_007

    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self.values: list[int] = []
        self.mul = 1
        self.inc = 0

    # Time: O(log MOD) for the modular inverse
    # Space: O(1) amortized
    def append(self, val: int) -> None:
        # store the preimage of val under x -> mul * x + inc, so later updates apply to it
        self.values.append((val - self.inc) * pow(self.mul, -1, self.MOD) % self.MOD)

    # Time: O(1)
    # Space: O(1)
    def add_all(self, inc: int) -> None:
        self.inc = (self.inc + inc) % self.MOD

    # Time: O(1)
    # Space: O(1)
    def mult_all(self, m: int) -> None:
        self.mul = self.mul * m % self.MOD
        self.inc = self.inc * m % self.MOD

    # Time: O(1)
    # Space: O(1)
    def get_index(self, idx: int) -> int:
        if idx >= len(self.values):
            return -1
        return (self.mul * self.values[idx] + self.inc) % self.MOD
