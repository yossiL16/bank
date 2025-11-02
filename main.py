from bankAccount import BankAccount

account1 = BankAccount("yossi", 1000)
account2 = BankAccount("dani", 500)
account1.transfer_founds(account2,200)
print(account1.__str__())
