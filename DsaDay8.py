# Remove leading zero from a list of integer
#sample input [0,0,1,2,0,3,0,0,4]
# write a function to remove leading zeros from alist of interger
#Logic: use list slicing or a loop to remove
#output [1,2,0,3,0,0,4]
# def remove_leading_zeros(lst):
#     for i, value in enumerate(lst):
#         if value != 0:
#             return lst[i:]  # Slice from the first non-zero element
#     return []  # Return empty list if all elements were zero

# # Sample Input
# sample_input = [0, 0, 1, 2, 0, 3, 0, 0, 4]
# output = remove_leading_zeros(sample_input)

# print(output)  # [1, 2, 0, 3, 0, 0, 4]

# Find the first missing positive integer
# question: Write a function to find the missing positive integer in a list of unsorted integer
# Logic: Use a loop and repositionn elements to place each positive integer at its respective index
# Sample input:[3,4,-1,,1] 
# expected Output:2
# def first_missing_positive(nums):
#     n = len(nums)
    
#     # Step 1: Reposition elements to their respective index
#     for i in range(n):
#         # Place nums[i] at index nums[i] - 1 if it's within [1, n]
#         # and not already at the correct position
#         while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
#             # Swap elements
#             correct_idx = nums[i] - 1
#             nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
            
#     # Step 2: Find the first index where the value is incorrect
#     for i in range(n):
#         if nums[i] != i + 1:
#             return i + 1
            
#     # If all positions are correct, the missing number is n + 1
#     return n + 1

# # Testing with sample input [3, 4, -1, 1]
# print(first_missing_positive([3, 4, -1, 1]))  # Expected Output: 2


#Full Binary Tree
#each node has either 0 or 2 childern
#no node has a single child

#complete Binary Tree
#All lvels except possibly the last are completely filled
#Nodes in the last level are filled from left to right


#Perfect Binary Tree
#all Internal nodes have exactly two nodes
# All leaf nodes are at the same level

# #BINARY SEARCH TREE
# WHY BINARY SEACRH TREE
# IF PERFORMS FASTER THAN BINARY TREE WHEN INSERTING AND DELETIN NODE
# SMALLER NODE TO LEFT SIDE AND BIGGER NODE IS RGHT SIDE

# class BSTNode:
#     def __init__(self, data):
#         self.data = data
#         self.leftChild = None
#         self.rightChild = None

# def insertNode(rootNode, nodevalue):
#     if rootNode.data ==None:
#         rootNode.data = nodevalue
#     elif nodevalue <= rootNode.data:
#         if rootNode.leftChild is None:
#             rootNode.leftChild = BSTNode(nodevalue)
#         else: 
#             insertNode(rootNode.leftChild, nodevalue)
 
#     else:
#         if rootNode.rightChild is None:
#             rootNode.rightChild = BSTNode(nodevalue)
#         else:
#             insertNode(rootNode.rightChild, nodevalue)


# def preOrderTraverse(rootNode):
#     if not rootNode:
#      return
#     print(rootNode.data, end=" ")
#     preOrderTraverse(rootNode.leftChild)
#     print(rootNode.data)
#     preOrderTraverse(rootNode.rightChild)

# def inOrderTraverse(rootNode):
#     if not rootNode:
#      return
#     print(rootNode.data, end=" ")
#     preOrderTraverse(rootNode.leftChild)
#     print(rootNode.data)
#     preOrderTraverse(rootNode.rightChild)

# def postOrderTraverse(rootNode):
#     if not rootNode:
#      return
#     print(rootNode.data, end=" ")
#     preOrderTraverse(rootNode.leftChild)
#     print(rootNode.data)
#     preOrderTraverse(rootNode.rightChild)        

# def searchNode(rootNode, nodeValue):
#       if rootNode.data == nodeValue:
#              print("The value is  found")
          
#       elif nodeValue < rootNode.data:
#          if rootNode.leftChild.data == nodeValue:
#              print("the value is found")
#       else:
#           if rootNode.rightChild.data == nodeValue:
#               print("The value is found")
#           else:
#              searchNode(rootNode.rightChild, nodeValue)
#              print("Not found")    
                        
      
# newBST = BSTNode(None)        
# insertNode(newBST, 70)
# insertNode(newBST, 50)
# insertNode(newBST, 90)
# insertNode(newBST, 30)
# insertNode(newBST, 60)
# insertNode(newBST, 80)
# insertNode(newBST, 100)
# insertNode(newBST, 20)
# insertNode(newBST, 40)
# preOrderTraverse(newBST)
# print()
# inOrderTraverse(newBST)
# print()
# postOrderTraverse(newBST)
# print()
# searchNode(newBST,90)

#EXCEPTION HANDLING

# try:
#     a = int(input("Enter first number"))
#     b = int(input("Enter second number"))
#     print(a/b)
# except ZeroDivisionError:
#     print("cant divivde by zero")
# except ValueError:
#     print("Enter only integer value")
# except:
#     print("ABC")    

# try:
#     a = int(input("Enter first number"))
#     b = int(input("Enter second number"))
#     print(a/b)
# except (ZeroDivisionError, ValueError) as msg:
#     print(msg)    


# try:
#     a = int(input("Enter first number"))
#     b = int(input("Enter second number"))
#     print(a/b)
# except ZeroDivisionError:
#     print("cant divide by zero")
# except ValueError:
#     print("Enter only integer value :")
# else:
#     print("Everything is ok")        
# finally:
#     print("I always excuted")


# import logging
# logging.basicConfig(filename="newfile.txt", level=logging.DEBUG)
# try:
#     a = int(input("Enter first integer no"))
#     b = int(input("Enter second integer no"))
#     print(a/b)
# except (ZeroDivisionError, ValueError) as message:
#     print(message)
#     logging.exception(message)
# print("Logging level is set up. Check 'newfile.txt' for log details. ")    


# import csv
# f = open("employee.csv", "a")
# a = csv.writer(f)
# # a.writerow(["EmpId","Emp Name", "Emp Age"])

# empid = int(input("Enter your empid:"))
# empName = input("Enter employee name :")
# age = int(input("Enter employee age: "))
# print("file has created")
# a.writerow(["empid","empName","age"])

#col name = StudId | studName | phy | chem | math | Total | Percentage | Result
#input : studied, studename phy, chem, math
#calculate : total, percentage
#check condition all paper marks >= 40 pass else fail

# import csv
# f = open("student.csv", "a")
# a = csv.writer(f)
# a.writerow(["StudId"])











        
















































