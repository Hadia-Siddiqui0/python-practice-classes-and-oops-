class BankAccount:
    def __init__(self,name,number,balance):
        self.name=name
        self._number=number
        self.__balance=balance
        self.transactions=[]

    def deposit(self,amount):
        if (amount>0):
            self.__balance=self.__balance+amount
            print(f"amount added {amount}")
            self.transactions.append(f"{self.name} deposit {amount}")
        else:
            print("this amount is not allowed")
        
    def transfer(self,amount,another_account):
        if(amount>self.__balance):
            print(f"insufficient amount")
        else:
            self.__balance=self.__balance-amount
            another_account.deposit(amount)
            print(f"amount is added in {another_account} and now your balance is {self.__balance}")
            self.transactions.append(f"{self.name} sends {amount}") 
            self.transactions.append(f"{another_account} recieved {amount}")
               

    def withdraw(self,amount):
        if (self.__balance>=amount):
            self.__balance=self.__balance-amount
            print(f"your amount is now: {amount}")
            self.transactions.append(f"{self.name} withdraw {amount}")
        else:
            print("insufficient amount")

    def CheckBalance(self):
        print(f"current balance is {self.__balance}")

    def show_transaction(self):
        if (self.transactions != []):
            print(f"{self.transactions}")
        else:
            print("no transaction happened")


person_2=BankAccount("amna",3025,4040000)

person_1=BankAccount("Hadia",3024,100000000)
person_1_deposit=person_1.deposit(5000)
person_1_withdraw=person_1.withdraw(600)
person_1.transfer(1000,person_2)

person_1_check=person_1.CheckBalance()
person_2.CheckBalance()
person_1.show_transaction()
person_2.show_transaction()



