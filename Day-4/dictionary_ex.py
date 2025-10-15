# employee={"id":1,
#           "name":"Sam",
#           "salary":55000.50}

# print("Employees Details as follows: ")
# for key,value in employee.items():
#     print(key, "->", value)

# #adding key in dictionary
# employee["city"]="Muscat"
# print('\nDictionary after adding City\n')

# for key,value in employee.items():
#     print(key, "->", value)

# del employee["salary"]
# print("\nEmployee Details After deleting Salary \n")
# for key,value in employee.items():
#     print(key, "->", value)

#Only show the key and value
employee={"id":1,
          "name":"Sam",
          "salary":55000.50}

print('\nAll keys from Employee')
for k in employee.keys():
    print(k,end="\t")

print('\nAll Values from Employee \n')
for v in employee.values():
    print(v,end="\t")

print('\n Key : Value')
for k,v in employee.items():
    print(k," :",v)

print('Dictionary as follows')
print(employee)