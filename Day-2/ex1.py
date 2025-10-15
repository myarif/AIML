#FOR Loop (We know the loop (Expected))

# print("Print 0 to 9 \n")
# for i in range(10):
#     print(i)
#     print("wow")

# print("Printing Number from 1 to 10")
# for i in range (1,11):
#     print(i)

# for i in range (10):
#     print(i+1)

# for i in range(3,5):
#     print(i)

# for item in range(100):
#     print(item+1,end=" ") #same line
#     print(item+1,end="\t") #tab line

#list

# employees=['Raj', 'Sam', 'Anu', 'Ri'] #we used square parentheses
# for e in employees:
#     print(e)

# products=["Facewash", "Sunscream", "Facial Kit", "Lip Glows", "Lip Balm", 'Hair Oil']
# for items in products:
#     print(items)

#String
# for ch in 'Nexpert Academy':
#     print(ch,end=" ")

# name=input("Enter Your Name: \t")
# print('Characters of your name as follows: \n')
# for ch in name:
#     print(ch)

#range
# num=int(input("Please enter number to find out table: \t"))
# print(f"Table of Number {num} as follow \n")
# for i in range(1,11):
#     print(f"{num}*{i}=\t{num*i}")

#tuple
#example of for loop to iterate through tuple


players=('MSD','VK', 'KL', 'RS')
for player in players:
    print(player)

players=('MSD','VK', 'KL', 'RS') #just the first letter
for player in players:
    print(player[0])