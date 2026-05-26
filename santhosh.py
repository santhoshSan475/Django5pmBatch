class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance

    def checkBalance(self):
        return f"hey {self.name}, your account balance will be {self.__balance}"


user1 = BankAccount("santhosh",10000)
user1.checkBalance()        
        