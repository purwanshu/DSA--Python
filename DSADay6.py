# text="purwanshu is studying"
# words = text.split()
# print(words)
# reverse_word = words[::-1]
# result = " ".join(reverse_word)
# print(result)

# #Insertion Sort time complexity o(n2)
# def insertionSort(array):
#     for i in range(1,len(array)):
#         key=array[i]
#         j=i-1
#         while j>=0 and array[j]>key:
#             array[j+1]=array[j]
#             j-=1
#         array[j+1]=key
#         print(array)
#         print()
# array=[5,3,6,8,2]
# print("Original Array:",array)
    # insertionSort(array)

# arr = [20,12,10,15,2]
# for i in range(len(arr)):
#     min  = i

# j = i+1
# while j < len(arr):
#     if arr[j]<arr[min]:
#         min = j

# class New:        
#     def __init__(self):
#         self.a=10 
# Obj1=New()
# Obj2=New()
# Obj3=New()
# #Obj1.a=20
# print(Obj1.a)
# print(Obj2.a)
# print(Obj3.a)

# class New:
#      a = 10
#      def __init__(self):
#            self.name="prashant"
    
# obj1 =New()
# obj2 =New()
# obj3 =New()
# New.a =50    


# class College:
#     collegename= "Modern College"
#     def __init__(self):
#         self.studentname = "prashant"

# principal = College()
# teacher = College()
# accountant = College()
# print("principal=",principal.collegename,"....",principal.studentname)
# print("teacher =",teacher.collegename,"....",teacher.studentname)
# print("accountant=",accountant.collegename,"....",accountant.studentname)
# College.collegename="HBD"
# principal.studentname="prashant jha"
# print("principal=",principal.collegename,"|",principal.studentname)
# print("teacher=",teacher.collegename,"|",teacher.studentname)
# print("accountant=",accountant.collegename,"|",accountant.studentname)       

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