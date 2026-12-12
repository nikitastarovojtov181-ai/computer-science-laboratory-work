class Account:
    def __init__(self, number, owner, balance=0):
        if balance < 0:
            raise ValueError("Остаток должен быть положительным")
        self.number = number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")
        if self.balance < amount:
            raise ValueError("Недостаточно средств")
        self.balance -= amount

    def __repr__(self):
        return f"Account({self.number!r}, {self.owner!r}, {self.balance})"