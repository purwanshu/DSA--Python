# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None

# class Linkedlist:
#     def __init__(self):
#         self.head = None

# linkedlist = Linkedlist()

# linkedlist.head = Node(5)
# second          = Node(10)
# third           = Node(15)
# fourth          = Node(20)

# #connecting node
# linkedlist.head.next = second
# second.next = third
# third.next = fourth 

# #display linkedlist
# while linkedlist.head.next  != None:
#     print(linkedlist.head.data,"|",linkedlist.head.next,"->", end="")
#     linkedlist.head = linkedlist.head.next

# class Node:
#     def __init__(self, data):
#         self.data = data      # instance variable
#         self.next = None


# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None

#     # Add Node at End
#     def addNode(self, value):
#         self.node = Node(value)

#         if self.head is None:
#             self.head = self.node
#             self.tail = self.node
#         else:
#             self.tail.next = self.node
#             self.tail = self.node

#     # Add Node at Beginning
#     def addBeginning(self, value):
#         self.node = Node(value)

#         if self.head is None:
#             self.head = self.node
#             self.tail = self.node
#         else:
#             self.node.next = self.head
#             self.head = self.node

#     # Add Node in Between
#     def addBetween(self, position, value):

#         if position <= 0:
#             print("Invalid Position")
#             return

#         self.node = Node(value)

#         temp = self.head
#         count = 1

#         while count < position - 1 and temp is not None:
#             temp = temp.next
#             count += 1

#         if temp is None:
#             print("Position Out of Range")
#         else:
#             self.node.next = temp.next
#             temp.next = self.node

#     # Display Linked List
#     def display(self):
#         temp = self.head

#         if self.head is None:
#             print("Linked List is Empty")
#         else:
#             while temp is not None:
#                 print(temp.data, end=" -> ")
#                 temp = temp.next

#             print("None")


# if __name__ == '__main__':

#     object = LinkedList()

#     while True:

#         print("\n1. Add Node Linkedlist")
#         print("2. Add Node in Beginning")
#         print("3. Add Node in Between")
#         print("4. Add Node in End")
#         print("5. Display Linkedlist")
#         print("6. Exit")

#         ch = int(input("Enter your choice: "))

#         # Add Node
#         if ch == 1:
#             value = int(input("Enter value for node: "))
#             object.addNode(value)
#             print("Node added successfully")

#         # Add at Beginning
#         elif ch == 2:
#             value = int(input("Enter value: "))
#             object.addBeginning(value)
#             print("Node added at beginning")

#         # Add in Between
#         elif ch == 3:
#             position = int(input("Enter position: "))
#             value = int(input("Enter value: "))

#             object.addBetween(position, value)
#             print("Node added in between")

#         # Add at End
#         elif ch == 4:
#             value = int(input("Enter value: "))
#             object.addNode(value)
#             print("Node added at end")

#         # Display
#         elif ch == 5:
#             object.display()

#         # Exit
#         elif ch == 6:
#             print("Program Ended")
#             break

#         else:
#             print("Invalid Choice")

# # when the main problem can be divided into similar sub problem then we use recursion
# #recursion uses stack memeory

# def factorial(num):
#     if num <=1:
#         return 1
#     return num * factorial(num-1)

# print(factorial(4))

# def capitalizeFirst(arr):

#     result = []
#     if len(arr) == 0:
#         return result
    
#     result.append(arr[0][0].upper() * arr[0][1:])
#     return result * capitalizeFirst(arr[1:])

# print(capitalizeFirst(['car', 'taco', 'banana']))

# def power(base, exponent):
#     if exponent == 0:
#         return 1
#     return base * power(base, exponent-1)

# print(power(2,0))
# print(power(2,2))
# print(power(2,4))

# def productofArray(arr):
#     if len(arr) ==0:
#         return 1
#     return arr[0] * productofArray(arr[1:])

# print(productofArray([1,2,3]))
# print(productofArray([1,2,3,10]))

# def reverse(string):
#     if len(string) <= 1:
#      return string
#     return string[len(string)-1] + reverse(string[0:len(string)-1])

# print(reverse('python'))
# print(reverse('appmiller'))

# def recursivRange(num):
#     if num <= 0:
#        return 0
#     return num + recursivRange(num - 1)
  
# print(recursivRange(6)) 

# def ispallindrome(string):
#     if len(string) ==0:
#         return True
#     if string[0] != string[len(string)-1]:
#         return False
#     return ispallindrome(string[1:-1])

# print(ispallindrome('kiran bhabhi '))
# print(ispallindrome('B'))

#someRecursive solution

# def someRecursive(arr, cb):
#     if len(arr) == 0:
#         return False
#     if not(cb(arr[0])):
#         return someRecursive(arr[1:], cb)
#     return True

# def isOdd(num):
#     if num%2==0:
#         return False
#     else:
#         return True
    
# print(someRecursive([1,2,3,4], isOdd))
# print(someRecursive([4,6,8,9], isOdd))  
# print(someRecursive([4,6,8], isOdd))      



#Tree
#there are two ways to store the data 
# -Linked list
#- array

# class Tree:
#     def __init__(self,data):
#         self.data=data
#         self.child=[]

#     def __str__(self,level=0):
#         ret="   "*level+str(self.data)+"\n"
#         for child in self.child:
#             ret+=child.__str__(level+1)
#         return ret

#     def addChild(self,object):
#         self.child.append(object)
#     print("Tree Node Added")


# rootNode=Tree("Drinks")
# Hot=Tree("Hot")
# Cold=Tree("Cold")
# Tea=Tree("Tea")
# Coffee=Tree("Coffee")
# NonAlcoholic=Tree("Non-Alcoholic")
# Alcoholic=Tree("Alcoholic")
# GreenTea=Tree("Green Tea")
# BlackTea=Tree("Black Tea")

# rootNode.addChild(Hot)
# rootNode.addChild(Cold)
# Hot.addChild(Tea)
# Hot.addChild(Coffee)
# Cold.addChild(NonAlcoholic)
# Cold.addChild(Alcoholic)
# Tea.addChild(GreenTea)
# Tea.addChild(BlackTea)

# print(rootNode)


# class Tree:
#     def __init__(self,data):
#         self.data=data
#         self.child=[]

#     def __str__(self,level=0):
#         ret="   "*level+str(self.data)+"\n"
#         for child in self.child:
#             ret+=child.__str__(level+1)
#         return ret

#     def addChild(self,object):
#         self.child.append(object)
#     print("Tree Node Added")


# N1=Tree("N1")
# N2=Tree("N2")
# N3=Tree("N3")
# N4=Tree("N4")
# N5=Tree("N5")
# N6=Tree("N6")
# N7=Tree("N7")
# N8=Tree("N8")
# N9=Tree("N9")

# N1.addChild(N2)
# N1.addChild(N3)
# # N3.addChild(N3)
# # N3.addChild(N4)
# # N5.addChild(N5)
# # N5.addChild(N6)
# # N7.addChild(N7)
# # N7.addChild(N8)

# print(N1)


#Rotation Array
#input :[1,2,3,4,5]
#output :[4,5,1,2,3]


