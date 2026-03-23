class BankAccount():
    bankname = "BIO"
    Branch = "Mahidpur"
    
    def __init__(self, deposit, withdraw_amount):
        self.deposit = deposit
        if withdraw_amount > deposit:
            print("Withdraw amount cannot be greater than deposit!")
            self.withdraw_amount = 0
        else:
            self.withdraw_amount = withdraw_amount
        self.total = self.deposit - self.withdraw_amount

    def get_data(self):
        print(f'Bank_name :{self.bankname}')
        print(f'Branch_Bank :{self.Branch}')
        print("Deposit:", self.deposit)
        print("Withdraw:", self.withdraw_amount)
        print("Total balance:", self.total)


# Example usage:
b1 = BankAccount(2000, 1000)  # Withdraw more than deposit
b1.get_data()

print("...................................................")
b2 = BankAccount(500, 300)  # Valid withdraw
b2.get_data()
