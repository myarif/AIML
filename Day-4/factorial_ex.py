# def factorial(num):
#     if((num==0)or(num==1)):
#         return 1
#     else:
#         return num*factorial(num-1)

# num=int(input('Enter a number to find out factorial: '))
# print(f'Factorial of {num} is: ',factorial(num))

#EXERCISE write a python function which converts inches to cms
#1 inch = 2.5cm

# def inch_converter(num):
#         return num*2.5

# num=int(input('Enter Inch: '))
# print(f'The CentiMeter amount {num} is: ',inch_converter(num))

#OR
# def inch_to_cm(num):
#         return num*2.5

# num=int(input('Enter inches: '))
# print(f'{num} inches are equal to {inch_to_cm(num)}cm')

#write a funtion to find out the table of given number
#TOLONG TGK BALIK, ADA TERLEPAS DISPLAY NAME
def gen_table(num):
        for i in range(1,11):
                print(f'{num}*{i}=\t{(num*i)}')
number=int(input('Enter Number to findout table: '))
gen_table(number)