class invalidMarks(Exception):
    pass
def check_marks(marks):
    if(marks<0):
        raise invalidMarks('Makrs should not be negative')
    elif(marks>50):
        raise invalidMarks('Marks should be within 0-50')

    else:
        print(f'Marks {marks} is accepted')