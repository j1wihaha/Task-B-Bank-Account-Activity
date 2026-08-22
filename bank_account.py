class BankAccount:
    def __init__(self, owner, balance=0):
        self._owner = owner
        self._balance = balance
        if balance < 0:
            raise ValueError("You can't open an account with a negative balance.")

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        self._balance += amount
        if amount <= 0:
            raise ValueError("Please enter a deposit amount greater than zero.")

    def withdraw(self, amount):
        self._balance -= amount
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self._balance:
            raise ValueError("Insufficient funds")

    def __str__(self):
        return f"{self._owner}: {self._balance:.2f}"

if __name__ == "__main__":
    print("BankAccount starter. Run: python test_bank_account.py")