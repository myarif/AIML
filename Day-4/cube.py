#Exercise:
print("Write a function to find out the cube of given number")
#5 : 5*5*5 (e.g cube of 5 is 5*5*5 means 125)

# def cube(num):
#     return num*num*num
# given_num=int(input('Enter Number to find out cuve of number: '))
# print('Number is: {given_num} cube is' ,cube(given_num))


#Exercise: write a function to find out bonus of given salary
#function take salary as input and return bonus (10% of salary)

def bonus(num):
    return num*0.1
given_salary=int(input('Enter Salary: '))
print(f'Your Salary is: {given_salary} Bonus is' ,bonus(given_salary))