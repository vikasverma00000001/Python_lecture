class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    # Create debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("total balance = ", self.get_balance())

        # Create credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited")
        print("total balance = ", self.get_balance())

    def get_balance(self):
        return self.balance    

acc1 = Account(10000, 12345)  
acc1.debit(1000)
acc1.credit(500)
acc1.credit(2000000000000000000000000)


