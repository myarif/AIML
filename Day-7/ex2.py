# import random

# print('Random Number from 1 to 1000')
# print(random.randint(1,1000))

# import random
# name=input('Enter Your Name: ')
# luckyNumber=random.randint(1,10)
# print(f'Welcome Mr.\\Mrs. {name} Coupon Number: {luckyNumber}')
# if(luckyNumber==1):
#     print('you have won Proton X50')
# elif(luckyNumber==3):
#     print('you have won a Ipad')
# elif(luckyNumber==9):
#     print('you have won Iphone')
# else:
#     print('Better Luck Next Time')

#Question Sendiri
# how to make this number non repetative?

import random
def findwinner():
    name=input('Enter Your Name: ')
    luckyNumber=random.randint(1,10)
    print(f'Welcome Mr.\\Mrs. {name} Coupon Number: {luckyNumber}')
    if(luckyNumber==1):
        print('you have won Proton X50')
    elif(luckyNumber==3):
        print('you have won a Ipad')
    elif(luckyNumber==9):
        print('you have won Iphone')
    else:
        print('Better Luck Next Time')



    
    

    



