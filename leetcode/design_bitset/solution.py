class Bitset:
    # Time: O(n)
    # Space: O(n)
    def __init__(self, size: int) -> None:
        # ASCII '0'/'1' per bit; a pending flip is a flag, so flip never touches the array
        self.bits = bytearray(b"0") * size
        self.flipped = False
        self.ones = 0

    # Time: O(1)
    # Space: O(1)
    def fix(self, idx: int) -> None:
        self._set(idx, 1)

    # Time: O(1)
    # Space: O(1)
    def unfix(self, idx: int) -> None:
        self._set(idx, 0)

    # Time: O(1)
    # Space: O(1)
    def flip(self) -> None:
        self.flipped = not self.flipped
        self.ones = len(self.bits) - self.ones

    # Time: O(1)
    # Space: O(1)
    def all(self) -> bool:
        return self.ones == len(self.bits)

    # Time: O(1)
    # Space: O(1)
    def one(self) -> bool:
        return self.ones > 0

    # Time: O(1)
    # Space: O(1)
    def count(self) -> int:
        return self.ones

    # Time: O(n)
    # Space: O(n)
    def to_string(self) -> str:
        bits = self.bits.translate(bytes.maketrans(b"01", b"10")) if self.flipped else self.bits
        return bits.decode()

    # Time: O(1)
    # Space: O(1)
    def _set(self, idx: int, value: int) -> None:
        stored = ord("0") + (value ^ self.flipped)
        if self.bits[idx] != stored:
            self.bits[idx] = stored
            self.ones += 1 if value else -1
