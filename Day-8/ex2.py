# from ourpack import calc

# fnum=float(input('Enter first number: '))
# snum=float(input('Enter Second number: '))
# op=input('Choose operation =,-,*,/ : ')
# if(op=='+'):
#     print('Result: \t',calc.add(fnum,snum))
# elif (op=='-'):
#     print('Result: \t',calc.sub(fnum,snum))
# elif (op=='*'):
#     print('Result: \t',calc.multi(fnum,snum))
# elif (op=='/'):
#     print('Result: \t',calc.div(fnum,snum))
# else:
#     print('Wrong operation choice')

##############
# from ourpack import calc

# try:
#     fnum=float(input('Enter first number: '))
#     snum=float(input('Enter Second number: '))
#     op=input('Choose operation =,-,*,/ : ')
#     if(op=='+'):
#         print('Result: \t',calc.add(fnum,snum))
#     elif (op=='-'):
#         print('Result: \t',calc.sub(fnum,snum))
#     elif (op=='*'):
#         print('Result: \t',calc.multi(fnum,snum))
#     elif (op=='/'):
#         print('Result: \t',calc.div(fnum,snum))
#     else:
#         print('Wrong operation choice')
# except Exception as e:
#     print('Error!!!',e)

# finally:
#     print('End of program')

#######

# from ourpack import calc

# try:
#     fnum=float(input('Enter first number: '))
#     snum=float(input('Enter Second number: '))
#     op=input('Choose operation =,-,*,/ : ')
#     if(op=='+'):
#         print('Result: \t',calc.add(fnum,snum))
#     elif (op=='-'):
#         print('Result: \t',calc.sub(fnum,snum))
#     elif (op=='*'):
#         print('Result: \t',calc.multi(fnum,snum))
#     elif (op=='/'):
#         print('Result: \t',calc.div(fnum,snum))
#     else:
#         raise ValueError
# except ZeroDivisionError as ze:
#     print('Division by 0 not allowed',ze)
# except ValueError as ve:
#     print('Error in values',ve)
# except Exception as e:
#     print('Error!!!',e)
# finally:
#     print('End of program')

#################

from ourpack import calc
while True:
    try:
        fnum=float(input('Enter first number: '))
        snum=float(input('Enter Second number: '))
        op=input('Choose operation =,-,*,/ : ')
        if(op=='+'):
            print('Result: \t',calc.add(fnum,snum))
        elif (op=='-'):
            print('Result: \t',calc.sub(fnum,snum))
        elif (op=='*'):
            print('Result: \t',calc.multi(fnum,snum))
        elif (op=='/'):
            print('Result: \t',calc.div(fnum,snum))
        else:
            raise ValueError
    except ZeroDivisionError as ze:
        print('Division by 0 not allowed',ze)
    except ValueError as ve:
        print('Error in values',ve)
    except Exception as e:
        print('Error!!!',e)
    choice=input('Do you want continue, if yes press y: ').lower() ##tak kisah dia enter y or Y dia akan accepted.
    if(choice!='y'):
        print('Bye')
        break