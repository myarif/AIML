# import math
# import random
# my_num=int(input('Enter number to find out the suare root: '))
# print(f'Square root of {my_num} is: ',math.sqrt(my_num))

# print('Your lucky Number from 1 to 100 is: ',random.randint(1,100))

# #To Check function inside module

import math
import inspect

# # Get only functions defined in math module
# functions = inspect.getmembers(math, inspect.isbuiltin)

# for n,func in functions:
#     print(n)

#OR
# print(functions)

##Exp
print(math.sin(45))

deg=int(input('Degree to find out cos: '))
print('Cos {deg} is: ',math.cos(deg))