class ProductOfNumbers:
    # Time: O(1)
    # Space: O(n) for n numbers added
    def __init__(self) -> None:
        # prefix products of the numbers added since the last zero
        self.prefix = [1]

    # Time: O(1) amortized
    # Space: O(1) amortized
    def add(self, num: int) -> None:
        if num == 0:
            self.prefix = [1]
        else:
            self.prefix.append(self.prefix[-1] * num)

    # Time: O(1)
    # Space: O(1)
    def get_product(self, k: int) -> int:
        if k >= len(self.prefix):
            return 0
        return self.prefix[-1] // self.prefix[-1 - k]
