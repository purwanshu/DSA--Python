# import re
# count=0
# pattern =re.compile

# matcher = pattern.finditer("A function in python is defined by a def statement.python The general syntax looks like this: def function-name(parameter list): Statement, i.e the function body . The paramtere python list consists of none of more parameter")

# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurences: ",count)    


# import re
# count=0
# matcher=re.finditer("Hi","HiHiHiHi")

# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurrences: ",count)    

# import re
# obj = input("Enter any character")
# objmatch= re.finditer(obj,"a7b @k9z")

# for match in objmatch:
#     print(match.start(),"...",match.end(),"...",match.group())


# import re
# a = input("enter string to perform match operation :")
# mtch = re.match(a, "python is very important language")
# print(mtch)
# if mtch!=None:
#     print("match found at begining level")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("there is no mtching at begining level")


# import re
# a = input("enter string to perform match operation")
# mtch = re.fullmatch(a,"pythonisvery")
# print(mtch)
# if mtch!=None:
#     print("match found")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("Full match not found")    


# import re
# s=input("Enter Mail  id: ")
# m=re.fullmatch("\w[a-zA-Z0-9_.]*@gmail[.]com",s)
# if m!=None:
#     print("valid E-Mail Id")
# else:
#     print("Invalid E-Mail id")    


# import re
# s=input("Enter Mail id: ")
# m=re.fullmatch("\w[a-zA-Z0-9_.]*@rbunagpur.in[.]com",s)
# if m!=None:
#     print("valid E-Mail Id")
# else:
#     print("Invalid E-Mail id")    

# import re
# mo = input("enter mobile number")
# obj =re.fullmatch("[0-9]\d{9}",mo)
# if obj!=None:
#     print("Valid mobile number")
# else:
#     print("Invalid mobile number")    

# import re
# a = input("Enter string to perform match operation :")
# mtch = re.search(a, "python sss dynamic lannn")
# print(mtch)
# if mtch!=None:
#     print(mtch.start()," ",mtch.end()," ",mtch.group())
# else:
#     print("There is no matching aywhere")    


# import re
# mtch = re.findall('[A-Z]',"abch3hdh5bk7ZQ$&*")
# print(mtch)

# import re
# obj = re.sub('[a-zA-Z]','X','2345 ABCD Fabc deff')
# print(obj)

# import re
# obj = re.sub('[a-zA-Z]','*','2345 ABCD Fabc deff')
# print(obj)


# import re
# obj = re.subn('[0-7]','@','ab3gd6nk17')
# print(obj)
# print("the string is=",obj[0])
# print("the number of replacement is=",obj[1])

# import re
# f1=open("input.txt","r")
# f2=open("output.txt","w")
# for line in f1:
#     list=re.findall("[7-9]\d{9}",line)
#     for n in list:
#         fw.write(n)



# import re

# # Open input file in read mode
# with open("input.txt", "r") as f1:
    
#     # Open output file in write mode
#     with open("output.txt", "w") as f2:
        
#         # Read file line by line
#         for line in f1:
            
#             # Find all 10-digit numbers starting with 7, 8, or 9
#             numbers = re.findall(r"[7-9]\d{9}", line)
            
#             # Write each number into output file
#             for number in numbers:
#                 f2.write(number + "\n")

# # Retrieve and display output file content
# with open("output.txt", "r") as f:
#     print("Numbers found in file:\n")
#     print(f.read())






# import re

# f1 = open("input.txt", "r")
# f2 = open("output.txt", "w")

# for line in f1:
#     numbers = re.findall("[7-9]\d{9}", line)
    
#     for n in numbers:
#         f2.write(n + "\n")

# f1.close()
# f2.close()

# import os,sys
# fname=input("enter file name: ")
# if os.path.isfile(fname):
#    print("File exists:",fname)
#    f=open(fname,"r")
# else:
#    print("File does not exists:",fname)
#    sys.exit(0)
# lcount=wcount=ccount=0
# for line in f:
#    lcount=lcount+1
#    ccount=ccount+len(line)
#    words=line.split() 
#    wcount=wcount+len(words)
# print("the number of Lines:",lcount)

# print("the number of words:",wcount)

# print("the number of Character:",ccount)

# class Graph:
#     def __init__(self, vertices):
#         self.V = vertices

#         self.matrix = [[0 for _ in range(vertices)]
#                        for _ in range(vertices)]
        
#     def add_edge(self, u, v):
#         self.matrix[u][v] = 1
#         self.matrix[v][u] = 1
    
#     def remove_edge(self, u, v):
#         self.matrix[u][v] = 0
#         self.matrix[v][u] = 0

#     def display(self):
#         for row in self.matrix:
#             print(row)
    
   


# g = Graph(4)    
# print()
# g.add_edge(0, 1)
# g.add_edge(0, 2)
# g.add_edge(1, 3)
# g.add_edge(2, 3)
# g.remove_edge(0, 1)
# g.display()


#HASHING IS A TECHNIQUE USED TO CONVERT DATA INTO A FIXED SIXE VALUE CALLED A HASH VALUE OR HASH CODE

#Interviwe
#what is a hash function 
# a hash function converts input - fixed index
#ex- hash("apple")
#Formula:--- index = key % 10


# class Hashtable:
#     def __init__(self, size):
#         self.size = size
#         self.table = [[] for _ in range(size)]


#     def hash_function(self, key):
#         return key % self.size
    
#     def insert(self, key):
#         index = self.hash_function(key)
#         self.table[index].append(key)

#     def display(self):
#         print(self.table)    

# h = Hashtable(10)
# h.insert(15)
# h.insert(25)
# h.insert(35)
# h.display()       


