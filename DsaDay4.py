# salary = int(input("Enter the salary: "))   
# rating = int(input('Enter your performance appraisal rating: '))
# increment = 0
# if rating >= 1 and rating<=3:
#     increment = salary*10/100
# elif rating>3.1 and rating<=4:
#     increment = salary*30/100
# elif rating>4.1 and rating<=5:
#     increment = salary*40/100
# else:
#     print("Invalid rating")
# print('Increment Salary:',increment+salary)

# salary=float(input("Enter Salary: "))
# rating=float(input("Enter your performance appraisal rating: "))
# inc=0
# if rating>=1 and rating<=3:
#     inc=salary*0.1
# elif rating>=3.1 and rating<=4:
#     inc=salary*0.3
# elif rating>=4.1 and rating<=5:
#     inc=salary*0.4
# else:
#     print("Invalid Ratings")
# print("Incremented Salary: ",inc+salary)

# salary=float(input("Enter Salary: "))
# rating=float(input("Enter your performance appraisal rating: "))
# inc=0
# if rating>=1 and rating<=3:
#     inc=salary*0.1
# elif rating>=3.1 and rating<=4:
#     inc=salary*0.3
# elif rating>=4.1 and rating<=5:
#     inc=salary*0.4
# else:
#     print("Invalid Ratings")
# print("Incremented Salary: ",inc+salary)

# salary=float(input("Enter Salary: "))
# rating=float(input("Enter your performance appraisal rating: "))
# inc=0
# if rating>=1 and rating<=3:
#     inc=salary*0.1
# elif rating>=3.1 and rating<=4:
#     inc=salary*0.3
# elif rating>=4.1 and rating<=5:
#     inc=salary*0.4
# else:
#     print("Invalid Ratings")
# print("Incremented Salary: ",inc+salary)

# basicSalary=int(input("Enter Salary: "))
# HRA=basicSalary*0.2
# TA=basicSalary*0.3
# DA=basicSalary*0.45
# print("HRA:",HRA)
# print("TA:",TA)
# print("DA:",DA)
# print("Gross Salary: ",basicSalary+HRA+TA+DA)

#INPUT="aabbbeeeffff"
#OUTPUT=a2b3e3f4
# name="aabbbbeeeeeffggg"
# newname={}
# for i in range(len(name)):
#     key=name[i]
#     count=0
#     for j in range(len(name)):
#         if key==name[j]:
#             count+=1
#     newname[key]=count
# for i,j in newname.items():
#     print(i,j,sep='',end='')


#Binary Search
# def BinarySearch(array, target):
#    low = 0
#    high = len(array) - 1
#    while low <= high:
#        mid = (low + high) // 2
#        if array[mid] == target:
#            return mid
#        elif array[mid] < target:
#            low = mid + 1
#        else:
#            high = mid - 1
#    return -1

# array=[2,4,5,9,11,13,14,15,19,20,22,23,27,30,32,39,42,44,45,49,51,53,54,55,59,60,62,63,67,70,72,79]
# target=72
# result = BinarySearch(array, target)
# if result == -1:
#    print("Element not found in the array.")
# else:
#     print("Element found at index:", result)

#Bubble Sort
# def bubblesort(array):
#     for i in range(len(array)-1):
#         for j in range(0, len(array) - i - 1):
#             if array[j] > array[j + 1]:
#                 temp = array[j]
#                 array[j] = array[j + 1]
#                 array[j + 1] = temp

# array =[64,34,25,12,22,11,90]
# bubblesort(array)
# print("Sorted array:", array)

# mylist=[5,7,8,3,7,8,9,2,3]
# newlist=[]

# for i in range(len(mylist)):
#     count=0
#     key=mylist[i]
#     j =i+1
#     while j<len(mylist):
#         if key == mylist[j]:
#             newlist.append(key)
#         j = j+1 
# print(len(newlist))         


#class and object. Object is also called as reference variable. It is used to access the members of the class. It is created by using the class name followed by parentheses. It is used to call the constructor of the class. It is used to call the methods of the class. It is used to access the attributes of the class.
# class Name:
#     age = 30
#     def display(self):
#         print("Hello World")
# obj = Name()
# print(obj.age)       
# obj.display()

# class Student:
#     def __init__(self):
#         self.name = "John"
#         self.age = 20

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)    

# # stuObj = Student()      
# # print(stuObj)  

# class Message:
#     def __init__(self):
#         print("I am a constructor")
#     def shows(self):
#         print("class program")

# obj = Message()
# obj.shows()
# obj2 = Message()            

#parameterized constructor
# class StudentInfo:
#  def __init__(self,name,age,rollno):
#      self.name = name
#      self.age = age
#      self.rollno = rollno

# def displayStudentInfo(self):
#     print("Name:", self.name)
#     print("Age:", self.age)
#     print("Roll No:", self.rollno)

#     studentObj = StudentInfo("Purwanshu",21,101)
#     studentObj.displayStudentInfo()



# studentObj = StudentInfo("Purwanshu",21,101)
# print(studentObj.name)
# print(studentObj.age)
# print(studentObj.rollno)

# satck implementation without size limit
# 1.push
# 2.pop
# 3.peek
# 4.isEmpty
#isfull
#delete stack
#display stack


# import sys
# class Stack:
#     def __init__(self):
#         self.myStack=[] #Empty Stack 

#     def push(self, value):
#         self.myStack.append(value)
#         print("Element Pushed.")
    
#     def display(self):
#         print(self.myStack)
    
#     def isEmpty(self):
#         if self.myStack==[]:
#             return True
#         else:
#             return False

#     def pop(self):
#         if self.isEmpty():
#             print("satck is empty")
#         else:
#             print(self.myStack.pop())   

#     def peek(self):
#         if self.isEmpty():
#             print("stack is empty")
#         else:
#             print(self.myStack)

#     def deleteStack(self):
#         self.myStack = None                 


# obj=Stack()
# print("Stack Created.")
# while True:
#     print()
#     print("--STACK MENU OPERATIONS--")
#     print("1. Push Operation")
#     print("2. Display")
#     print("3. Pop Operation")
#     print("7. Exit")
#     ch=int(input("Enter Your Choice:"))
#     if ch==1:
#         value=int(inpu,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,                                                                                                                                                                                                           
#         obj.push(value)
#     elif ch==2:
#         obj.display()
#     else:
#         exit()

# #Stack Implementation using List/Array -> Size Limit
# class Stack:
#     def __init__(self, size):
#         self.myStack=[] #Empty Stack 
#         self.stackSize=size #size defined 

#     def push(self, value):
#         if self.isFull():
#             print("Stack is Full.")
#         else:
#             self.myStack.append(value)
#             print("Element Pushed.")
       
#     def display(self):
#         print(self.myStack)
    
#     def isEmpty(self):
#         if self.myStack==[]:
#             return True
#         else:
#             return False
    
#     def isFull(self):
#         if len(self.myStack)==self.stackSize:
#             return True
#         else:
#             return False
    
#     def pop(self):
#         if self.isEmpty():
#             print("Stack is Empty")
#         else:
#             print(self.myStack.pop())
    
#     def peek(self):
#         if self.isEmpty():
#             print("Stack Empty")
#         else:
#             print(self.myStack[-1])
    
#     def deleteStack(self):
#         self.myStack=None

# size=int(input("Enter Size of Stack: "))
# obj=Stack(size)
# print("Stack Created.")
# while True:
#     print()
#     print("--STACK MENU OPERATIONS--")
#     print("1. Push Operation")
#     print("2. Display")
#     print("3. Pop Operation")
#     print("4. Peek Operation")
#     print("5. Delete Stack")
#     print("7. Exit")
#     ch=int(input("Enter Your Choice:"))
#     if ch==1:
#         value=int(input("Enter value to push: "))
#         obj.push(value)
#     elif ch==2:
#         obj.display()
#     elif ch==3:
#         obj.pop()
#     elif ch==4:
#         obj.peek()
#     elif ch==5:
#         obj.deleteStack()
#     else:
#         exit()

# mylist = [5,7,2,3,7,8,2,3,3]
# newdict={}
# for i in range(len(mylist)):
#     count=0
#     key=mylist[i]
#     j = 1
#     while j<len(mylist):
#         if key == mylist[j]:
#             count+=1
#         j=1
#         if count>1:
#             newdict[key]=count
# max=newlist
# print(max)            

