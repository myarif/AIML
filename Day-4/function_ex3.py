#default parameter in functions
# def info(id, name, city='KL'):
#     print(f"Details as follows \nID: {id} Name: {name} City: {city}")

# info(1,'Sam','New Delhi')
# info(101, 'Xi')
# info(103, 'Chang')

# we want to create a single method that can able to add 2 numbers, 3 numbers, 4 numbers or numbers
# and return correct total
# def add(n1,n2=0,n3=0,n4=0,n5=0):
#     return n1+n2+n3+n4+n5

# print("result: ",add(1,2))
# print("result: ",add(5,3,1,4,10))
# print("result: ",add(5,25,10))

#-----------------------
# def add(*nums):
#     return sum(nums)

# print("Sum of 1,10,11 is: ",add(1,10,11))
# print("Sum of 5,2 is: ",add(5,2))
# print("Sum of 10,10,100,100,200,219,19 is: ",add(10,10,100,100,200,219,19))

#OR
def findMax(*nums):
    return max(nums)

#OR MAX
print("Maximum of 1,10,11 is: ",max(1,10,11))
print("Maximum of 5,2 is: ",max(5,2))
print("Maximum of 10,10,100,100,200,219,19 is: ",max(10,10,100,100,200,219,19))

#OR MIN
print("min of 1,10,11 is: ",min(1,10,11))
print("min of 5,2 is: ",min(5,2))
print("min of 10,10,100,100,200,219,19 is: ",min(10,10,100,100,200,219,19))

