
# # mytuple = ("purwanshu", "kumar", "singh","kiran bhabhi","anshul bhaiya",23,3,15,77,"sandip")

# # print(mytuple)
# # print(type(mytuple))

# # mytuple[2] = "kunal"
# # print(mytuple)

# # init_tuple = ()
# # print(init_tuple.__len__())

# # init_tuple_a= 'a','b'
# # init_tuple_b= ('a','b')
# # print(type(init_tuple_a == intit_tuple_b))

# init_tuple_a= '1','2'
# init_tuple_b= ('3','4')
# print(type(init_tuple_a + init_tuple_b))

# l = [1,2,3,]
# init_tuple = ('Python',) * (l.__len__() - l[::-1][0])
# print(init_tuple)   

# init_tuple= ('Python',) * 3
# print(type(init_tuple))

# init_tuple= (1,) * 3
# init_tuple[0] = 2
# print(init_tuple)

# init_tuple= ((1,2),) * 7
# print(init_tuple)
# print(len(init_tuple[3:8]))

# mydict = {
#     101: "purwanshu",
#     102: "kumar",
#     103: "singh",           
#     104: "kiran",
#     105: "anshul",   
#     104: "kiran",
#     101: "singh"
# }
# print(mydict)

# # a = mydict[101]
# # print(a)
# mydict[101] = "peter"
# print(mydict)   

# for x in mydict:
#     print(x)

# for x in mydict.values():
#     print(x)   
#
# printing key and value both
# for x, y in mydict.items():
#     print(x,y)     

#adding a new key :value pair
# mydict["mobile_no"]= 5656563737
# print(mydict)

# mydict.pop(101)
# print(mydict)

# a = {(1,2):1,(2,3):2,(4,5):3}
# print(a[(4,5)])

# a = {'a':1,'b':2,'c':3}
# print(a['a','b'])  key error

# arr ={}
# arr[1] =1
# arr['1'] = 2
# arr[1] += 1
# print(arr)
# sum =0 
# for k in arr:
#     sum += arr[k]
# print(sum)

# my_dict = {}
# my_dict[1] = 1
# my_dict['1'] = 2
# my_dict[1.0] = 4
# print(my_dict)
# sum = 0
# for k in my_dict:
#     sum += my_dict[k]
# print(sum)

# my_dict = {}
# my_dict[(1,2,4)] = 8
# my_dict[(4,2,1)] = 10
# my_dict[(1,2)] = 12
# sum = 0
# for k in my_dict:   
#     sum += my_dict[k]
# print(sum)
# print(my_dict)

# box = {}
# jars = {}
# crates = {}
# box['biscuit'] = 1
# box['cake'] = 3
# jars['jam'] = 4
# crates['box'] = box
# crates['jars'] = jars
# print(len(crates[box]))

# dict = {'c':97,'a':96,'b':98}
# for _ in sorted(dict):
#     print(dict[_])

# rec = {"Name" : "Python" , "Age":"20"}
# r = rec.copy()
# print(id(r)  == id(rec))

# rec = {"Name" : "Python" , "Age":"20" , "Addr" : "NJ" , "Country" : "USA"}
# idl = id(rec)
# del rec
# rec = {"Name" : "Python" , "Age":"20" , "Addr" : "NJ" , "Country" : "USA"}
# id2 = id(rec)
# print(idl == id(rec))

# def frequency_count(lst):
#     freq = {}

#     for item in lst:
#         if item in freq:
#             freq[item] += 1
#         else:
#             freq[item] = 1

#     return freq


# numbers = [1, 2, 3, 2, 1, 4, 2, 3, 1]

# print(frequency_count(numbers))

# num = 123
# a =num % 10
# num = num // 10
# b = num % 10
# c = num // 10
# rev = a*100 + b*10 + c*1
# print(rev)

#123456 = 654321
# num = 123456
# a =num % 10
# num = num // 10 
# b = num % 10
# c = num // 10

# print(rev)

# amount = int(input("Please enter the amount for withdraq :"))
# print(" 100 notes =" ,amount//100)
# print(" 50 notes =" ,(amount%100)//50)
# print(" 20 notes =" ,((amount%100)%50)//20)
# print(" 10 notes =" ,(((amount%100)%50)%20)//10)
# print(" 5 notes =" ,((((amount%100)%50)%20)%10)//5)