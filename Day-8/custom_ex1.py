class invalidAge(Exception):
    pass
def check_age(age):
    if(age<=0):
        raise invalidAge('Age should not be negative')
    if(age<18):
        raise invalidAge('Age should be greater than 18 years')
    if(age>=150):
        raise invalidAge('Unrealistic Age')
    else:
        print(f'Age {age} is accepted')

try:
    userage=int(input('Enter your age: '))
    check_age(userage)
except invalidAge as e:
    print('Invalid Age: ',e)
except Exception as ex:
    print('Error !!!',ex)