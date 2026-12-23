class Bank:
    # Time: O(n)
    # Space: O(n)
    def __init__(self, balance: list[int]) -> None:
        self.balance = list(balance)

    # Time: O(1)
    # Space: O(1)
    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if not self._exists(account2) or not self.withdraw(account1, money):
            return False
        return self.deposit(account2, money)

    # Time: O(1)
    # Space: O(1)
    def deposit(self, account: int, money: int) -> bool:
        if not self._exists(account):
            return False
        self.balance[account - 1] += money
        return True

    # Time: O(1)
    # Space: O(1)
    def withdraw(self, account: int, money: int) -> bool:
        if not self._exists(account) or self.balance[account - 1] < money:
            return False
        self.balance[account - 1] -= money
        return True

    # Time: O(1)
    # Space: O(1)
    def _exists(self, account: int) -> bool:
        return 1 <= account <= len(self.balance)
