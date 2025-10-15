# numbers = [10, 25, 30, 40, 2, 1]

# print('Original List')
# for num in numbers:
#     print(num, end=" ")

# even_number=list(filter(lambda x: x%2==0, numbers))

# print('\nEven Numbers from list as follows')
# for num in even_number:
#     print(num, end=" ")

#you have following list
# our_list=[4,2,5,6,7,3,1,10]
#write code using filter to find out all the number less than 5 from the list

# print('Original list')
# for num in our_list:
#     print(num,end=" ")

# our_list=list(filter(lambda x: x<5, our_list))

# print('\nNumber less than 5 as follows: ')
# for num in our_list:
#     print(num,end=" ")

#OR

# print('Original list')
# for num in our_list:
#     print(num,end=" ")

# our_numbers=list(filter(lambda x: x<5, our_list))

# print('\nNew list as follows: ')
# for num in our_numbers:
#     print(num,end=" ")

# student_marks={'Sam':60,
#                'Raj':55,
#                'Mihir':35,
#                'Sandy':45,
#                'Niraj':76,
#                'Deep':40,
#                'Garima':54}

# print('All Students')
# print(student_marks)
# pass_students=dict(filter(lambda item: item[1]>=50, student_marks.items()))
# print('Passes Student')
# print(pass_students)

#OR

#filter example in dictionary
# student_marks={'Sam':60,
#                'Raj':55,
#                'Mihir':35,
#                'Sandy':45,
#                'Niraj':76,
#                'Deep':40,
#                'Garima':54}

# print('All Students')
# for k,v in student_marks.items():
#     print(f'Name: {k} -> Marks {v}')
# print(student_marks)
# pass_students=dict(filter(lambda item: item[1]>=50, student_marks.items()))
# print('Passes Student')
# print(pass_students)
# for k,v in pass_students.items():
#     print(f'Name: {k} -> Marks {v}')


#
# student_marks={'Sam':60,
#                'Raj':55,
#                'Mihir':35,
#                'Sandy':45,
#                'Niraj':76,
#                'Deep':40,
#                'Garima':54}

# print('All Students')
# for k,v in student_marks.items():
#     print(f'Name: {k} -> Marks {v}')
# print(student_marks)
# pass_students=dict(filter(lambda item: item[1]>=50, student_marks.items()))
# print('Passes Student')
# print(pass_students)
# for k,v in pass_students.items():
#     print(f'Name: {k} -> Marks {v}')

# sort_pass_students=dict(sorted(pass_students.items(), key=lambda x: x[1]))
# print('Ascending Order')
# print(sort_pass_students)
# sort_pass_students_desc=dict(sorted(pass_students.items(), key=lambda x: x[1], reverse=True))
# print('Descending Order')
# print(sort_pass_students_desc)

####### (Tolong check balik,ada second last tertinggal****)
student_marks={'Sam':60,
               'Raj':55,
               'Mihir':35,
               'Sandy':45,
               'Niraj':76,
               'Deep':40,
               'Garima':54}

print('All Students')
for k,v in student_marks.items():
    print(f'Name: {k} -> Marks {v}')

pass_students=dict(filter(lambda item: item[1]>=50, student_marks.items()))

print('Passes Student')
for k,v in pass_students.items():
    print(f'Name: {k} -> Marks {v}')

sort_pass_students=dict(sorted(pass_students.items(), key=lambda x: x[1]))
print('Ascending Order')
for k,v in sort_pass_students.items():
    print(f'Name: {k} -. Marks {v}')


sort_pass_students_desc=dict(sorted(pass_students.items(), key=lambda x: x[1], reverse=True))

print('Descending Order')
for k,v in sort_pass_students_desc.items():
    print(f'Name: {k} -. Marks {v}')