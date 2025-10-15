#take user marks form user within 0 to 50
#if user enter outside [0-50] raise errir invalidMarks using Custom Exception
#Give chance to the user till, he/she entered valid marks

# class invalidMarks(Exception):
#     pass
# def check_marks(marks):
#     if(marks<0):
#         raise invalidMarks('Makrs should not be negative')
#     elif(marks>50):
#         raise invalidMarks('Marks should be within 0-50')

#     else:
#         print(f'Marks {marks} is accepted')

# while True:

#     try:
#         usermarks=int(input('Enter your Marks: '))
#         check_marks(usermarks)
#     except invalidMarks as e:
#         print('Invalid Marks: ',e)
#     except Exception as ex:
#         print('Error !!!',ex)
#     else:
#         print('Recorded')
#         break
#     choice=input('Do you wanna re-enter marks? if yes press y: ').lower()
#     if(choice!='y'):
#         print('Bye')
#         break                


##################
from ourpack import mark

while True:

    try:
        usermarks=int(input('Enter your Marks: '))
        mark.check_marks(usermarks)
    except mark.invalidMarks as e:
        print('Invalid Marks: ',e)
    except Exception as ex:
        print('Error !!!',ex)
    else:
        print('Recorded')
        break
    choice=input('Do you wanna re-enter marks? if yes press y: ').lower()
    if(choice!='y'):
        print('Bye')
        break                