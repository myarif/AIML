# def display():
#     print('Welcome to Recap of functions')

# def welcome(name):
#     print('Welcome to function Mr.\\Ms.: ',name)

# def cube(num):
#     cube_num=num*num*num
#     print(f'Cube of given Number: {num} is = \t {cube_num}')

# def squre(num):
    
# welcome('sam')
# display()
# my_num=int(input('Enter Number to find out Cube: '))
# cube(my_num)

#-----------------------------------------------------------------------------
# def display():
#     print('Welcome to Recap of functions')

# def welcome(name):
#     print('Welcome to function Mr.\\Ms.: ',name)

# def cube(num):
#     cube_num=num*num*num
#     print(f'Cube of given Number: {num} is = \t {cube_num}')

# def square(num):
#     return num*num

# # welcome('sam')
# # display()
# # my_num=int(input('Enter Number to find out Cube: '))
# # cube(my_num)
# username=input('Enter User Name: ')
# my_num=int(input('Enter number to find out cube and square: '))
# #Daripada sini macam mana nak buat dia tulis welcome 'name' dan result
# welcome(username)
# cube(my_num)
# sqnum=square(my_num)
# print(f'Square of {my_num} is: {sqnum}')

#OR

# def display():
#     print('Welcome to Recap of functions')

# def welcome(name):
#     print('Welcome to function Mr.\\Ms.: ',name)

# def cube(num):
#     cube_num=num*num*num
#     print(f'Cube of given Number: {num} is = \t {cube_num}')

# def square(num):
#     return num*num

# welcome('sam')
# display()
# my_num=int(input('Enter Number to find out Cube: '))
# cube(my_num)
# username=input('Enter User Name: ')
# my_num=int(input('Enter number to find out cube and square: '))
# #Daripada sini macam mana nak buat dia tulis welcome 'name' dan result
# welcome(username)
# cube(my_num)
#                                                                             #kat sini tak dak tukaq dengan bawah " square {sqnum}" berbanding contoh di atas

# print(f'Square of {my_num} is: ,square {sqnum}')

#===================================================================
#Without Return Function:

def salBonus(salary):
    bonus=salary*0.1
    print(f'Salary {salary}, Bonus {bonus}')

my_sal=float(input('Enter Salary to Find out bonus: '))
salBonus(my_sal)
print(f'Salary after Bonus: ')  #Katanya tak leh print this part, kalau tak letak 'Return'

#With Return Function:

# def salBonus(salary):
#     return salary*0.1

# my_sal=float(input('Enter Salary to Find out bonus: '))
# bonus=salBonus(my_sal)
# print(f'Salary {my_sal}, Bonus {bonus}')
# print(f'Salary after Bonus: ',{my_sal+bonus})