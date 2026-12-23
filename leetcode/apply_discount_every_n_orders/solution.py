class Cashier:
    # Time: O(p), p = number of products
    # Space: O(p)
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]) -> None:
        self.n = n
        self.discount = discount
        self.price_of = dict(zip(products, prices, strict=True))
        self.customers = 0

    # Time: O(k), k = items on the bill
    # Space: O(1)
    def get_bill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        bill = sum(self.price_of[p] * a for p, a in zip(product, amount, strict=True))
        if self.customers % self.n == 0:
            return bill * (100 - self.discount) / 100
        return float(bill)
