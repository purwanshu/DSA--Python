# mylist = ["purwanshu","Ashish","komal","ankush","Ashish",77,"sandip",60,52,"purwanshu"]

# print(mylist)
# print(type(mylist))#<List>
# print(mylist[0])#purwanshu
# print(mylist[1])#Ashsish
# print(mylist[2])#komal
# print(mylist[-1])#purwanshu
# print(mylist[2:5])# n=5,n-1=4 komal","anskush",'Ashish
# print(mylist[:5]) # n=5 , n-1=4 "purwanshu","ashish,"komal,"ankush","Ashishs"
# print(mylist[1:])
# print(mylist[1:8:2])
# mylist[2]="Akshay"
# print(mylist)
# if "ankush" in mylist:
#     print("yes ankush is available")
# else:
#     print('not avilable')

# mylist.append('harsh')
# mylist.append("laxman")
# print(mylist)
# mylist.insert(3,"sanket")
# print(mylist)

# mylist.remove("sandip")
# print(mylist)

# newlist = mylist.copy() # cloning
# print(newlist)

# mylist = [['purwanshu', 'jha'],['85,56'],[440022,"yyy"]]
# print("example of multidimensional list: ")
# print(mylist)
# print(mylist[row][col])
# print(mylist[0][0])
# print(mylist[0][1])
# print(mylist[1][0])
# print(mylist[2][0])
# print(mylist[2][1])

# list2=[50,25.50,'purwanshu']
# #del list2[2]
# del list2
# print(list2)

# list2=[50,25.50,'purwanshu']
# list2.clear()
# print(list2)

# name= "purwanshu"
# print(name)
# myname=list(name)
# print(myname)

# mylist=[44,22,77,0,9,88]
# mylist.sort()
# mylist.reverse()
# print(mylist)
# newlist = mylist
# print(id(mylist))
# print(id(newlist))
# for i in mylist:
#     print(i)

# mylist=[0,1,4,0,2,5]
# for i in mylist:
#     if i == 0:
#         mylist.remove(i)
#         mylist.append(i)
# print(mylist)        

# mylist=[7,3,9,2,8,5,8]
# mylist.sort()
# # print(mylist[-2])
# print(mylist)

# a=[1,2,3,4,5,6,7,8,9]
# a[::2]=10,20,30,40,50,60 #it will give an error
# print(a)

# a=[1,2,3,4,5]
# print(a[3:0:-1])

# arr=[[1,2,3,4],[4,5,6,7],[8,9,10,11],[12,13,14,15]]
# for i in range(0,4):#only focused on your rows
#    print(arr[i].pop())   

# arr = [1,2,3,4,5,6]
# for i in range(1,6):
#    arr[i - 1] = arr[i]

# for i in range(0,6):
#    print(arr[i],end = " ")   

# fruit_list1 = [ 'apple','berry','cherry','papaya']
# fruit_list2 = fruit_list1
# fruit_list3 = fruit_list1[:]
# fruit_list2[0] = 'guava'
# fruit_list3[1] = 'kiwi'

# sum = 0
# for ls in (fruit_list1,fruit_list2,fruit_list3):
#     if ls[0] == 'guava':
#         sum += 1
#     if ls[1] == 'kiwi':
#         sum += 20
# print(sum)            

# mylist=[]
# N = int(input("Enter the value of N :"))
# for i in range(N):
#     val = int(input("Enter the value: "))
#     mylist.append(val)
# #     print(mylist)
# for i in range(len(mylist)-1):
#     if i+1 in mylist:
#         sum +=abs(mylist[i]-mylist[i+1])
#         print(sum)

