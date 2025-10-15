# class Account:
#     def __init__(self,ac_holder,bal):
#         self.ac_holder=ac_holder
#         self.bal=bal
    
#     def deposit(self, amount):
#         self.bal+=amount
#         print('Balance after deposit',self.bal)

#     def withdraw(self,amount):
#         if(self.bal>=amount):
#             self.bal-=amount
#             print('Balance after withraw: ',self.bal)
#         else
#             print('Insufficient amount in account')
#             print('Transaction Failed!!!')
    
#     def show(self):
#         print(f'Account Holder Name: {self.ac_holder} Account Balance {self.bal}')

#check balik atas ni ada lagi

#==================================

# class Account:
#     def __init__(self, balance, ac_holder):
#         self.balance=balance
#         self.ac_holder=ac_holder
    
#     def get_balance(self):
#         return self.balance
    
# acc = Account(1000,'Sam')
# acc.balance=34000
# print(acc.balance)


#==================================

class Account:
    def __init__(self,ac_holder,bal):
        self.ac_holder=ac_holder
        self.bal=bal
    
    def deposit(self, amount):
        self.bal+=amount
        print('Balance after deposit',self.bal)

    def withdraw(self,amount):
        if(self.bal>=amount):
            self.bal-=amount
            print('Balance after withraw: ',self.bal)
        else:
            print('Insufficient amount in account')
            print('Transaction Failed!!!')
    
    def show(self):
        print(f'Account Holder Name: {self.ac_holder} Account Balance {self.bal}')

ac=Account('Sam',15000)
ac.show()
print('Please choose\n 1.Deposit 2.Withraw 3.Balance Info')                #This is the ecercise
choice=int(input())

if(choice==1):
    damount=float(input('Enter amount to deposit: '))
    ac.deposit(damount)
elif(choice==2):                                                          
    damount=float(input('Enter amount to withdraw: '))
    ac.withdraw(damount)
elif(choice==3):                                                          
    ac.show()
else:                                                            
    print('Wrong Choice')