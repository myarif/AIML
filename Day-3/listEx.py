# print("List Example One")

# my_list = [10, 20, 30, "Python", None, True, 12.45, 'Ravi']
# print('Number of items in list are:',len(my_list))
# for item in my_list:
#     print(item)

# print("Second Example of List")
# emps=["Sam", "Ravi", "Any", "Zoya", "Vi", "Sa", "Chang", "Neha"]
# print("Number of Employees",len(emps))
# print('All Employees')

#Can be like this
# for emp in emps:
#     print(emp,end=" ")

#Can be like this
# print(emps)

#Sort Example
#listName.sort()
# for emp in emps:
#     print(emp,end=" ")
# emps.sort()
# print("List after sorting")
# for e in emps:
#     print(e, end=" ")

    #Reverse example
    #listName.reverse()
# for emp in emps:
#     print(emp,end=" ")
# emps.sort()
# print('\n List after sorting')
# for e in emps:
#     print(e, end=" ")

# emps.reverse()
# print('\n Employees in Descending Order')
# for e in emps:
#     print(e, end=" ")



# append,remove, pop insert method

# emps=["sam", "ravi", "ani", "zoya", "vi", "sa", "chang", "neha"]
# print("Number of Employees",len(emps))
# for emp in emps:
#     print(emp,end=" ")

    # append : adds the item at the end of list
# newEmp=input("\nEnter employee name to add in list:\t")
# emps.append(newEmp)
# print('\nAfter adding New Employee: Number of Employee are:',len(emps))
# for emp in emps:
#         print(emp,end=" ")

#insert(index,item): This will add item at given index
# newEmp=input("\nEnter employee name to add in list:\t")
# pos=int(input("Enter Position where you want to insert inside list:\t"))
# emps.insert(pos,newEmp)
# print('\nAfter adding New Employee: Number of Employee are:',len(emps))
# for emp in emps:
#         print(emp,end=" ")

#Remove
# emps=["sam", "ravi", "ani", "zoya", "vi", "sa", "chang", "neha"]
# print("Number of Employees",len(emps))
# for emp in emps:
#     print(emp,end=" ")

# delEmp=input('\nEmployee to remove from the list: ')
# emps.remove(delEmp)
# print(f'Number of Employess after deleting {delEmp} in list are:',len(emps))
# for emp in emps:
#         print(emp,end=" ")


#Contoh Remove Nama yang Tak ada dalam List
# emps=["sam", "ravi", "ani", "zoya", "vi", "sa", "chang", "neha"]
# print("Number of Employees",len(emps))
# for emp in emps:
#     print(emp,end=" ")

# delEmp=input('\nEmployee to remove from the list: ')
# if delEmp in emps:
#     emps.remove(delEmp)
#     print(f'Number of Employess after deleting {delEmp} in list are:',len(emps))
#     for emp in emps:
#         print(emp,end=" ")
# else:
#     print(f'No Such Item {delEmp} in employee list')


#POP() example
# emps=["sam", "ravi", "ani", "zoya", "vi", "sa", "chang", "neha"]
# print("Number of Employees",len(emps))
# for emp in emps:
#     print(emp,end=" ")

# del_index=int(input('\nEnter Index to pop item: '))
# print('Pop Result: ',emps.pop(del_index))

# print("Number of Employess after pop() are:",len(emps))
# for emp in emps:
#     print(emp,end=" ")


#find out first and last element from the list
emps=["sam", "ravi", "ani", "zoya", "vi", "sa", "chang", "neha"]
print("Number of Employees",len(emps))
for emp in emps:
    print(emp,end=" ")

print('\n First Element of employee list is: ', emps[0])
print('\n Last Element of employee list is: ', emps[-1])

#OR cara di bawah pon boleh

# emps=["sam", "ravi", "ani", "zoya", "vi", "sa", "chang", "neha"]
# print("Number of Employees",len(emps))
# for emp in emps:
#     print(emp,end=" ")
# count=len(emps) #kena tambah ni
# print('\n First Element of employee list is: ', emps[0])
# print('\n Last Element of employee list is: ', emps[count-1])   #tukar ke count-1