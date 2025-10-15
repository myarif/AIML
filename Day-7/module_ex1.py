import math
import inspect

# num=int(input('Enter Number to find out the square root: '))
# print('Square root of {num} \t',round(math.sqrt(num),2))                    #Nak buat dia jadi 2 point sahaja instead of banyak, use round

functions = inspect.getmembers(math, inspect.isbuiltin)
print('All Function in math module')
for n, func in functions:
    print(n,end="\t")