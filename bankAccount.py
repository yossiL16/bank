

class BankAccount:

    def __init__(self, account_holder: str, initial_balance: float):

        self.holder = account_holder
        self.balance = initial_balance

    def transfer_founds(self, other_account, amount):

        if amount <= self.balance:
            other_account.balance += amount
            self.balance -= amount
            print("Transfer completed successfully!")

        else:
            print("There is not enough money in the account.")

    def __str__(self):
        return f"Account holder name: {self.holder}, The amount of money in the account right now is: {self.balance}."


















