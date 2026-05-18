#MCQ Answer
#Q1
# def func(value, values):
#     var = 1
#     values[0] = 44
# t = 3
# v = [1,2,3]
# func(t, v)
# print(t, v[0])    

#Q2
# def f(i, values = []):
#     values.append(i)
#     print(values)
# f(1)
# f(2)
# f(3)    

# #QUEUE DS:
# 1. EnQueue
# 2. DeQueue
# 3. display queue
# 4. isEmpty()
# 5. isFull()
# 6. 

# import sys
# class Queue:
#     def __init__(self, size):
#         self.myQueue =[]
#         self.queueSize = size

#     def isFull(self):
#         if len(self.myQueue) == size:
#             return True
#         else: 
#             return False

#     def enQueue(self, value):
#         if self.isFull():
#             print("Queue is Full")
#         else:
#             self.myQueue.append(value)
    
#     def display(self):
#         print(self.myQueue)
    
#     def isEmpty(self):
#         if self.myQueue == []:
#             return True
#         else:
#             return False

#     def deQueue(self):
#         if self.isEmpty():
#             print("Queue is empty")
#         else:
#             self.myQueue.pop(0)     
#     def peek(self):
#         if self.isEmpty():
#             print("Queue :")
#         else:

#     def deleteQueue(self):


# size = int(input("Enter the size of Queue : "))
# obj = Queue(size)
# print("Queue has created :")
# while True:
#     print("1. Enqueue Operation :")
#     print("2. Display Queue :")
#     print("3 delete operation :")
#     print("4. peek opration :")
#     print("5. delete Queue :")
#     print("6. Exit")
#     Choice = int(input("Enter your choice :"))
#     if Choice == 1:
#         value = int(input("Enter element to add in :"))
#         obj.enQueue(value)
#     elif Choice == 2:
#         obj.display()
#     elif Choice == 3:
#         obj.deQueue
#    elif Choice == 4:
#         obj.peek()
#     elif Choice == 5:
#         obj.deleteQueue()
#     elif Choice == 6:
#          sys.exit()     

# import sys

# class Queue:

#     def __init__(self, size):
#         self.myQueue = []
#         self.queueSize = size

#     def isFull(self):
#         if len(self.myQueue) == self.queueSize:
#             return True
#         else:
#             return False

#     def enQueue(self, value):
#         if self.isFull():
#             print("Queue is Full")
#         else:
#             self.myQueue.append(value)
#             print(value, "inserted into Queue")

#     def display(self):
#         print("Queue :", self.myQueue)

#     def isEmpty(self):
#         if self.myQueue == []:
#             return True
#         else:
#             return False

#     def deQueue(self):
#         if self.isEmpty():
#             print("Queue is Empty")
#         else:
#             removed = self.myQueue.pop(0)
#             print(removed, "deleted from Queue")

#     def peek(self):
#         if self.isEmpty():
#             print("Queue is Empty")
#         else:
#             print("Front element :", self.myQueue[0])

#     def deleteQueue(self):
#         self.myQueue = []
#         print("Queue Deleted")


# size = int(input("Enter the size of Queue : "))
# obj = Queue(size)

# print("Queue has created :")

# while True:

#     print("\n1. Enqueue Operation")
#     print("2. Display Queue")
#     print("3. Delete Operation")
#     print("4. Peek Operation")
#     print("5. Delete Queue")
#     print("6. Exit")

#     Choice = int(input("Enter your choice : "))

#     if Choice == 1:
#         value = int(input("Enter element to add : "))
#         obj.enQueue(value)

#     elif Choice == 2:
#         obj.display()

#     elif Choice == 3:
#         obj.deQueue()

#     elif Choice == 4:
#         obj.peek()

#     elif Choice == 5:
#         obj.deleteQueue()

#     elif Choice == 6:
#         sys.exit()

#     else:
#         print("Invalid Choice")

#MCQ 
#Q1
# fruit = {}
# def addone(index):
#     if index in fruit:
#         fruit[index] += 1
#     else:
#         fruit[index] = 1
# addone('Appl')
# addone('Banana')
# addone('apple')
# print(len(fruit))
 
# write a program to accept student name and marks from the keyboard and create a dictionary. Also display student marks by taking student name.        
# n=int(input("Enter the number of students :"))
# d={}
# for i in range(n):
#     name=input("Enter student name: ")
#     marks=input("Enter student marks:")
#     d[name]=marks 
# while True:
#     name=input("enter student name to get marks: ")
#     marks=d.get(name,-1)
#     if marks== -1:
#         print("student not found")
#     else:
#         print("the marks of ", name, "are ", marks) 
#     option=input("Do you want to find another student marks[yes|no]")
#     if option=="no":
#         break
# print("Thanks for using our application")           


# write a program to access each character of string in forward and backward directed by using while loop
#i/p="Learning pyhton is very easy

# Input string
s = "Learning python is very easy"

# # Forward direction using while loop
# print("Forward Direction:")
# i = 0
# while i < len(s):
#     print(s[i], end="")
#     i += 1

# # Backward direction using while loop
# print("\n\nBackward Direction:")
# i = len(s) - 1
# while i >= 0:
#     print(s[i], end="")
#     i -= 1

# # Input strings
# stringSent, stringRec = input().split()

# # Find missing character
# for ch in stringSent:
#     if stringSent.count(ch) != stringRec.count(ch):
#         print(ch)
#         break

# v=['a','e','i','o','u']
# w=input("Enter thr word  where we will seach the vowels: ")
# found=[]
# for i in w:
#     if i in v:
#         if i not in found:
#             found.append(i)
# print('Found vovels=',found)
# print('Unique vowels',len(found), 'from the given word=', w)            

# x,y,z = map(int, input().split())
# mylist =[] 
# for i in range(x):
#     a = int(input())
#     mylist.append(a)

# for j in mylsit:
#     if j>= y and j<=z:
#         print(j, end=' ')    
# import datetime

# date = datetime.datetime.now()

# print("It is now: {:%d/%m/%Y %H:%M:%S}".format(date))

# x=['A','B','C']
# y=['A','B','C']
# z=[1,2,3,4]
# print(x==y)
# print(x==z)
# print(x != z)

# val=[2**i for  i in range(1,6)]
# print(val)
# s=[i*i for i in range(1,11)]
# print(s) 

# squares={x:x*x for x in range(1,6)}
# print(squares)

# doubles={x:2*x for x in range(1,6)}
# print(doubles)

# a,b= [int(x) for x in input("enter 2 number: ").split()]
# print("product is :", a*b)

# a,b,c= [float(x) for x in input("enter 3 float number :").split()]
# print("the sum is :",a+b+c)

# mycart=[10,20,800,60,70]
# for item in mycart:
#     if item>400:
#         print("This is not in my budget")
#         continue
#     print(item)
# else:
#     print("you have purchased everything")
#username = "admin"
#password = "admin"

#Enter username
#Enter password

# while True:
#     username = input("Enter username :")
#     password = input("Enter password  :")
#     if username =='admin' and password == "admin"
#         print("login")
#         break
#     else:
#         print("invalid")    
        

#Tower of Honoi problem with recursion without recurson
# import time
class Tower:
    def __init__(self):
        print("Welcome to tower of hanoi game")
        print()
        print("given problem  A= [3,2,1]  B= []   c[]")
        print()
        print("expected Output A= []  B= []   C[3,2,1] ")
        self.A = []
        self.B = []
        self.C = []

    def tower(self,item):
        self.A.append(item)
        time.sleep(3)
        print("A=",self.A)
        print("item is tower A\n")
      
   
    def pass1(self):
        self.temp = self.A.pop(2)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=", self.A    ,"   ",    "B=",self.B     , "    ","C=",self.C)     
        print("Pass one completed=========\n")  

    def pass2(self):
        self.temp = self.A.pop(1)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=", self.A    ,"   ",    "B=",self.B     , "    ","C=",self.C)     
        print("Pass one completed=========\n") 

    def pass3(self):
        self.temp = self.A.pop(2)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=", self.A    ,"   ",    "B=",self.B     , "    ","C=",self.C)     
        print("Pass one completed=========\n")  

    def pass4(self):
        self.temp = self.A.pop(1)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=", self.A    ,"   ",    "B=",self.B     , "    ","C=",self.C)     
        print("Pass one completed=========\n")               

    def pass5(self):
        self.temp = self.A.pop(2)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=", self.A    ,"   ",    "B=",self.B     , "    ","C=",self.C)     
        print("Pass one completed=========\n")      

    def pass6(self):
        self.temp = self.A.pop(1)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=", self.A    ,"   ",    "B=",self.B     , "    ","C=",self.C)     
        print("Pass one completed=========\n") 

    def pass7(self):
        self.temp = self.A.pop(0)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=", self.A    ,"   ",    "B=",self.B     , "    ","C=",self.C)     
        print("Pass seven completed=========\n")

obj = Tower()
obj.tower(3)
obj.tower(2)
obj.tower(1)
obj.pass1()
obj.pass2()
obj.pass3()
obj.pass4()
obj.pass5()
obj.pass6()
obj.pass7()               

