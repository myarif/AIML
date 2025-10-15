#Assignment Operator: =, +=, -=
# price=float(input("Enter Product Price"))
# discount=price*0.10
# disPrice=price-discount
# print(f"Price: {price} \nDiscount: {discount} \nDiscountedPrice: {disPrice}")

# salary=50000.50
# bonus=5000.60

# print(f"Salary {salary} and Bonus {bonus}")

# salary+=bonus #salary=salary+bonus (+=)
# print("salary with Bonus",salary)


# salary=50000.50
# tax=500.60

# print(f"Salary {salary} and tax {tax}")

# salary-=tax #salary=salary-tax (-=)
# print("salary after tax",salary)

#Comparison operators: ==, >, >=, <, != etc.
#if(condition)
#code
#else
#code

# age=int(input("Enter your age"))
# if(age>=18):
#         print("You are eligible to cast your vote")
# else:
#         print("You are not eligible to cast your vote, Please Wait")

# print("End of Program")

# marks=int(input("Enter marks percentage without '%' sign"))
# if(marks<30):
#     print("Fail in Exam")
# else:
#     print("Clear the exam")

# ccessCode="wes12"
# accessCode=input("Enter Access Code")
# if(accessCode!="wes12"):
#     print("Invalid Access Code")
# else:
#     print("Welcome to your course")

# != means not equal to
# == means equal

# accessCode=input("Enter Access Code")
# if(accessCode=="wes12"):
#     print("Welcome to your course")
# else:
#     print("Invalid Access Code") 

# Logical operators: and, or, not.
# phyMarks=int(input("Enter Marks obatained in Physics"))
# cheMarks=int(input("Enter Marks obatained in Chemistry"))
# mathMarks=int(input("Enter Marks obatained in Mathematics"))

# if((mathMarks>=50) and (phyMarks>=55) and (cheMarks>=60)):
#     print("You are eligible to sit in pre exam of MBBS")
# else:
#     print("You have not got the required marks")

# idProof=input("Enter ID Proof you have")
# if((idProof=="passport")or(idProof=="dl")or(idProof=="voter id")):
#     print(f"Valid Id {idProof} we accept here")
# else:
#     print("only passport, dl and voter id are accepted as Identity Proof")
#     print(f"{idProof}:is not valid ID here")

mathMarks=int(input("Enter Marks obatained in Mathematics: "))
gapYear=int(input("Enter Year gap if any otherwise 0"))
if(mathMarks>=55) and (gapYear!=0):
    print("Not Eligible for BTech")
else:
    print("Eligible for Btech")
    
