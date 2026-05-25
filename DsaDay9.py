# '''create a Stack usign a linked list'''
# class Node:
#     def __init__(self, value = None):
#         self.value = value
#         self.next = None
        
# class Linkedlist:
#     def __init__(self):
#         self.head = None
    
#     def __iter__(self):
#         curNode = self.head
#         while curNode:
#             yield curNode
#             curNode = curNode.next
        
# class Stack:
#     def __init__(self):
#         self.Linkedlist = Linkedlist()
    
#     def __str__(self):
#         Values = [str(x.value) for x in self.Linkedlist]
#         return '\n'.join(Values)
    
#     def isempty(self):
#         if self.Linkedlist.head == None:
#             return True
#         else:
#             return False
    
    
#     def push(self, Value):
#         node = Node(Value)
#         node.next = self.Linkedlist.head
#         self.Linkedlist.head = node
        
#     def pop(self):
#         if self.isempty():
#             return "There is no any elemetn in the stack."
#         else:
#             nodeValue = self.Linkedlist.head.value
#             self.Linkedlist.head = self.Linkedlist.head.next
#             return nodeValue
        
#     def peek(self):
#         if self.isempty():
#             return "There is not any element in the stack"
#         else:
#             nodeValue = self.Linkedlist.head.value
#             return nodeValue
            
# customStack = Stack()
# customStack.push(1)
# customStack.push(2)
# customStack.push(3)

# print(customStack)
# print("Display top Values: ")
# print(customStack.peek())
# print("Pop top element: ")
# print(customStack.pop())
# print("Now check the stack again")
# print(customStack)

# class Node:
#     def __init__(self, value=None):
#         self.value = value
#         self.next = None

#     def __str__(self):
#         return str(self.value)
        
# class LinkedList:
#     def __init__(self):
#         self.head = None 
#         self.tail = None

#     def __iter__(self):
#         curNode = self.head
#         while curNode:
#             yield curNode
#             curNode = curNode.next


#QUEUE AND LINKEDLIST
# class Queue:
#     def __init__(self):
#         self.linkedlist = LinkedList()

#     def __str__(self):
#         values = [str(x) for x in self.linkedlist]
#         return ' '.join(values)

#     def enqueue(self, value):
#         newNode = Node(value) 
#         if self.linkedlist.head == None:
#            self.linkedlist.head = newNode                            
#            self.linkedlist.tail = newNode
#         else:
#             self.linkedlist.tail.next = newNode
#             self.linkedlist.tail = newNode

#     def isEmpty(self):
#         if self.linkedlist.head == None:
#             return True
#         else:
#             return False
               
#     def dequeue(self):
#         if self.isEmpty():
#             return "There is not any node in the Queue"
#         else:
#             tempNode = self.linkedlist.head           
#             if self.linkedlist.head == self.linkedlist.tail:
#                 self.linkedlist.head = None
#                 self.linkedlist.tail = None
#             else:
#                 self.linkedlist.head = self.linkedlist.head.next
#                 return tempNode

#     def peek(self):
#         if self.isEmpty():
#             return "There is not any node in the Queue"
#         else:
#             return self.linkedlist.head

#     def delete(self):
#         self.linkedlist.head = None
#         self.linkedlist.tail = None


# customQueue = Queue()
# customQueue.enqueue(1)
# customQueue.enqueue(2)
# customQueue.enqueue(3)
# print("Queue after enqueue")
# print(customQueue)
# print("Display top value:")
# print(customQueue.peek())
# print("Delete FIFO")
# print(customQueue.dequeue())
# print("Display queue again")
# print(customQueue)
# print("Delete FIFO")
# print(customQueue.dequeue())
# print("Display queue again")
# print(customQueue)

#GRAPHES
# TYPES DIRECTED AND UNDIRECTED
# class Graph:
#     def __init__(self):
#         self.adjacency_list = {}
        
#     def add_vertex(self, vertex):
#         if vertex not in self.adjacency_list:
#             self.adjacency_list[vertex] = []
#             return True
#         return False

#     def print_graph(self):
#         for vertex in self.adjacency_list:
#             print(vertex,":",self.adjacency_list[vertex])

#     def add_edge(self, vertex1, vertex2):
#         if vertex1 in self.adjacency_list.keys() and vertex2 in self.adjacency_list.keys():
#             self.adjacency_list[vertex1].append(vertex2)
#             return True
#         return False
    

# my_graph = Graph()
# my_graph.add_vertex("A")
# my_graph.add_vertex("B")
# my_graph.add_vertex("C")
# my_graph.add_vertex("D")
# my_graph.add_vertex("E")
# my_graph.print_graph()


'''
Graph consist of finite sets of vertices and edges which connects a pair of nodes.
Nodes and Links

Graphs - 
Directed and Undirected
Weighted Unweighted

If a graph is complete or almost complete -> Adjacency Matrix
If number of edges are limited -> Adjacency Matrix

Python Dictionary Implementation:
{
A: []
B: []
C: []
}
'''
# class Graph:
#     def __init__(self):
#         self.adjacency_list={}

#     def add_vertex(self,vertex):
#         if vertex not in self.adjacency_list.keys():
#             self.adjacency_list[vertex]=[]
#             return True
#         return False

#     def add_edge(self,vertex1,vertex2):
#         if vertex1 in self.adjacency_list.keys() and vertex2 in self.adjacency_list.keys():
#             self.adjacency_list[vertex1].append(vertex2)
#             return True
#         return False

    
#     def remove_avertex(self,vertex1,vertex2):
           
    
   
#     def print_graph(self):
#         for vertex in self.adjacency_list:
#             print(vertex,":",self.adjacency_list[vertex])


    


# my_graph=Graph()
# my_graph.add_vertex("A")
# my_graph.add_vertex("B")
# my_graph.add_vertex("C")
# my_graph.add_vertex("D")
# my_graph.add_vertex("E")
# my_graph.print_graph()

# my_graph.add_edge("A","B")
# my_graph.add_edge("A","C")
# my_graph.add_edge("A","D")

# my_graph.add_edge("B","A")
# my_graph.add_edge("B","E")

# my_graph.add_edge("C","A")
# my_graph.add_edge("C","D")

# my_graph.add_edge("D","A")
# my_graph.add_edge("D","C")
# my_graph.add_edge("D","E")

# my_graph.add_edge("E","B")
# my_graph.add_edge("E","D")
# my_graph.print_graph()


# class Graph:
#     def __init__(self):
#         self.adjacency_list = {}

#     def add_vertex(self, vertex):
#         if vertex not in self.adjacency_list.keys():
#             self.adjacency_list[vertex] = []
#             return True
#         return False

#     def add_edge(self, vertex1, vertex2):
#         if vertex1 in self.adjacency_list.keys() and vertex2 in self.adjacency_list.keys():
#             self.adjacency_list[vertex1].append(vertex2)
#             return True
#         return False

#     # REMOVE VERTEX METHOD
#     def remove_vertex(self, vertex):
#         if vertex in self.adjacency_list.keys():

#             # remove vertex from other lists
#             for other_vertex in self.adjacency_list:
#                 if vertex in self.adjacency_list[other_vertex]:
#                     self.adjacency_list[other_vertex].remove(vertex)

#             # delete the vertex
#             del self.adjacency_list[vertex]
#             return True

#         return False

#     def print_graph(self):
#         for vertex in self.adjacency_list:
#             print(vertex, ":", self.adjacency_list[vertex])


# my_graph = Graph()

# my_graph.add_vertex("A")
# my_graph.add_vertex("B")
# my_graph.add_vertex("C")
# my_graph.add_vertex("D")
# my_graph.add_vertex("E")

# my_graph.add_edge("A", "B")
# my_graph.add_edge("A", "C")
# my_graph.add_edge("A", "D")

# my_graph.add_edge("B", "A")
# my_graph.add_edge("B", "E")

# my_graph.add_edge("C", "A")
# my_graph.add_edge("C", "D")

# my_graph.add_edge("D", "A")
# my_graph.add_edge("D", "C")
# my_graph.add_edge("D", "E")

# my_graph.add_edge("E", "B")
# my_graph.add_edge("E", "D")

# print("Before Removing:")
# my_graph.print_graph()

# # remove vertex D
# my_graph.remove_vertex("D")

# print("\nAfter Removing D:")
# my_graph.print_graph()


# class Student:
#     @staticmethod
#     def get_personal_detail(firstname,lastname):
#         print("your personal detail=",firstname,lastname)


#     @staticmethod
#     def contact_detail(mobil_no, rollno):
#         print("your contact detail=",mobil_no, rollno)

# Student.get_personal_detail("prashant","jha")
# Student.contact_detail(565656566, 1001)            

#DESTRUCTOR WORKS AS A DEALLOCATION
# SINGLE LEVELE INHERITANCE 
# class College:
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):
#         print("Name: prashant jha")
#         print("Branch: Mechanical")

# obj = Student()
# obj.college_name()
# obj.student_info()           
# 
# MULTILEVEL INHERITANCE
# class College:
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):
#         print("Name:  Prahshant Jha")
#         print("Branch: Mechanical")

# class Exam(Student):
#     def subject(self):
#         print("Subject1: Design Engineering")
#         print("Subject2: Math")
#         print("Subject3: C-language")
# obj = Exam()
# obj.college_name()
# obj.student_info()
# obj.subject()                              

#MULTIPLE INHERITANCE
# class SubjMarks:
#     math = int(input("Enter paper marks of math :"))
#     DE = int(input("Enter you paper marks design engineering :"))
#     c = int(input("Enter paper marks of c language :"))
#     English = int(input("Enter your paper marks of english :"))
    

# class PractMarks:
#     cpract = int(input(" Enter you practical marks of c language"))


# class Result(SubjMarks,PractMarks):
# # print("if the student pass in both = subject and practicals paper then pass")
#  def total(self):
#         if self.math>=40 and self.DE>=40 and self.c>=40 and self.English>=40 and self.cpract>=20:
#          print("pass")
#         else:
#          print("Fail")
# obj = Result()
# obj.total                    

#PYTHON DOESNT SUPPORT THE METHOD AND OPERATOR OVERLOADING 
# ONLY SUPPORT CONSTRUTOR OVERLOADING

# class Rbi:
#     def home_loan(self):
#         print("home loan roi =8%")

#     def education_loan(self):
#         print("education loan is 9%")

# class Sbi:
#     def education_loan(self):
#         print("Education loan = 10%")
#         super().education_laon()


# obj = Sbi()
# obj.education_loan()


# class Rbi:
#     def __init__(self):
#         print("parent class constructor")
# class Sbi(Rbi):
#     def __init__(self):
#         print("child class constructor")

# obj = Sbi()                


