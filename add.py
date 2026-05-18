# age = 33
# p1 = 3.14
# name = "purwanshu"
# result = True
# print(type(age))
# print(type(p1))
# print(type(name))
# print(type(result))

#print(type(age) return the memory address of variable


# math = 50
# chem = 50
# phy = 50
# print(type(math))
# print(type(chem))
# print(type(phy))

#simple if

# print(2+2)
# print("2"+"2")
# a = int(input("Enter first number"))
# b = int(input("Enter the second number"))
# print(a+b)
#===========================================================================================================================

# #simple if 
# a =int(input("Enter any single digit :"))
# if a >0:
#     print("positive number")
# if a< 0:
#     print("negative number")
# if a ==0:
#     print("zero")

# day =input("Enter your day name:")
# if day =="SATURDAY" or day =="saturday" or day == "sunday" or day =="SUNDAY":
#     print("the weeknd")
# else:
#     print("working")

# per =65
# if per >=65:
#     print("grade A")
# elif per <=65 and per >=50:
#     print("Grade B")
# else:
#     print("Fail")    

# =================================================================================================
#upper case lower case sense


#chr = 98 
#ord function is used to convert into ASCI code
# chr = ord(input("Enter any one character:"))#b
# if chr >=65 and chr<=90:
#     print("upper case")
# elif chr >=97 and chr <=122:
#     print("lower case")
# elif chr >=48 and chr <=57:
#     print("digit")
# else:
#     print("special symbol")    
#============================================================================================================================

#membership operator
# name= "help4code"
# print('p' not in name)
# =========================================================================================================================================
# identity operator is used to check address of value either in same or not
# math = 50
# chem = 50
# print(math is chem)
#=========================================================================================================================

#for loop for(initialization; conditon; inc/dec)
# for i in range(2,11,2):#i=0
#     print(i)

# for i in range(5,0,-1):#i=0
#     print(i)
# for i in range(1,11):#i=0
#     print(i*2)

# for i in range(1,11):#i=0
#     print(i*2," ",i*3," ",i*4," ",i*5," ",i*11," ",i*12)
# print()
# for i in range(1,11):#i=0
#     print(i*13," ",i*14)    

# phy = int(input("Enter marks of phy"))
# math = int(input("Enter marks of math"))
# chem = int(input("Enter marks of chem"))
# total = math+phy+chem
# percentage = total/0.3
# print("Total=",total)
# print("percentage =",percentage)
# if phy >=40 and chem >=40 and math >=40:
#     print("pass")
# else:
#     print("Fail")
#     gender = input("Enter your gender M/F :")
# if percentage >=65 and gender == "M":
#     print("Eligible for placement")
# else:
#     print("Not Eligible")        

# for i in range (1,5):#i=4
#  if i ==4:
#     continue
# print(i,"   ")    

#zip()we can take multiple range function inside zip()
# for i,j in zip(range(1,6),range(5,0,-1)):
#     if i ==3 and j==3:
#         continue
#     print(i," ",j)

def hello():
    print("hello world")

    hello()
    hello()