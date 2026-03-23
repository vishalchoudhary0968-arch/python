class Bank_detial():
    bank_name = "BOI"
    IFCF_code = 1234590
    branch = "mahidpure"

    def __init__(self,input_name, input_accNo, input_id, input_bankbalance, input_password):
        #instance variable
        self.name = input_name
        self.accNo = input_accNo 
        self.id = input_id 
        self.bankbalance = input_bankbalance
        self.password = input_password

    def get_bankdetial(self):
        print(self.bank_name)
        print(self.branch)
        print(self.IFCF_code)
        print(self.name)
        print(self.id)
        print(self.accNo)

    def balance_enq(self):
        print(f"print your current balance {self.bankbalance}")

b1 = Bank_detial("vishal",231000,2,20,9303)
b1.get_bankdetial()


# class ke ander jo bhi bana h vo method kahlati h