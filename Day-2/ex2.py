#while loop (we dont know how many time(unexpected))

# ourNum=1
# print("Printing Numbers from 1 to 100")
# while(ourNum<=100):
#     print(ourNum,end=" ")
#     ourNum+=1

#break example

# ourNum=1
# print("Printing Numbers from 1 to 100 before we get the number divisible by 11")
# while(ourNum<=100):
#     if(ourNum%11==0):
#         break
#     print(ourNum,end=" ")
#     ourNum+=1

#continue example

# num=1                   #not visible by 11, 22, 33, 44, 66, 77, 88, 99
# while(num<=100):
#     if(num%11==0):
#         num+=1
#         continue
#     print(num,end="\t")
#     num+=1

# num=1                   #Odd Number, if you write contiune then else no need
# while(num<=100):
#     if(num%2==0):
#         num+=1
#         continue
#     print(num,end="\t")
#     num+=1

#example for above but for FOR loop
# for i in range(1,100):
#     if(i%5==0):
#         continue
#     print(i,end="\t")


#This is the wrong code
# correctPwd="abc123"
# pwd=input('Enter Password To Start The Game: ')
# while True:
#     if(correctPwd==pwd):
#         print('Welcome, Access Granted')
#         break 
#     if(correctPwd!=pwd):
#         print('Wrong Password, Try Again')
#         break

# Ni Yang Betul
# correctPwd="abc123"

# while True:
#     pwd=input('Enter Password To Start The Game: ')
#     if(correctPwd==pwd):
#         print('Welcome, Access Granted')

#         break 
#     else:
#         print('Wrong Password, Try Again')

#Tambah counter

correctPwd="abc123"
counter=0
while True:
    pwd=input('Enter Password To Start The Game: ')
    if(correctPwd==pwd):
        print('Welcome, Access Granted')
        break 
    else:
        print('Wrong Password, Try Again')
    counter+=1
    if(counter>=3):
        print('Blocked for Further Attempt')
        break

