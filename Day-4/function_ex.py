#def function_name(parameter)

#function without parameter
# def welcome():
#     print("Welcome to Functions")
#     print("Our First Function")

# welcome()

#function with parameter
# def welcome(name):
#     print("Welcome to Functions in Python Mr.\\Ms.:" ,name)

# username=input('Enter your name: \t')
# #function call
# welcome(username)

#funtion with parameter and return
# def add(num1,num2):
#     return num1+num2

# fnum=int(input("Enter first Number: "))
# snum=int(input("Enter second Number: "))
# print(f'Result after adding {fnum} and {snum} is = ',add(fnum,snum)) # kalau buang f depan tu dia akan print {fnum} and {snum}, kalau ada f, dia akan letak nilai

#multiple
def multi(num1,num2):
    return num1*num2

fnum=int(input("Enter first Number: "))
snum=int(input("Enter second Number: "))
print(f'Result after multiple {fnum} and {snum} is = ',multi(fnum,snum)) 