class BankAccount:
    def __init__(self,Account_holder,balance):
        self.Account_holder=Account_holder
        self.balance=balance

    @property    
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self,new_balance):
        if new_balance>=0:
         self.__balance=new_balance
        else:
           print("invalid")

a=BankAccount("Ayush",5000)

print(a.balance)

a.balance=(8000)
print(a.balance )  

a.balance=-5000  



            