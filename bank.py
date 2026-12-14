class InsufficientFunds(Exception):
    def __init__(self, balance, amount):
        super().__init__(f"Insufficient funds: balance {balance:.2f}, requested {amount:.2f}")
        self.balance = balance
        self.amount = amount


class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Starting balance cannot be negative")
        self.owner = owner
        self._balance = balance
        self._history = []  # (operation, amount, balance)

    @property
    def balance(self):
        return self._balance

    @property
    def statement(self):
        return "\n".join(
            f"{operation}: {amount:.2f} -> {balance:.2f} RON"
            for operation, amount, balance in self._history
        )

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._history.append(("deposit", amount, self._balance))
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise InsufficientFunds(self._balance, amount)
        self._balance -= amount
        self._history.append(("withdraw", amount, self._balance))
        return self._balance

    def __str__(self):
        return f"{self.owner}: {self._balance:.2f} RON"


if __name__ == "__main__":
    account = BankAccount("Ana", 100)
    print(account)                # Ana: 100.00 RON
    print(account.deposit(50))    # 150
    print(account.withdraw(30))   # 120
    print(account.balance)        # 120

    try:
        account.withdraw(500)
    except InsufficientFunds as e:
        print(e)

    try:
        account.deposit(-10)
    except ValueError as e:
        print(e)

    print(account.statement)