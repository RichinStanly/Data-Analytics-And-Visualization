#1.age above 50 fname,lname,age,prof

#2.age range 25 to 40 fname,lname,age,prof

#3.india work fname,lname,age,prof

#4.india work and age above 50 fname,lname,age

#5.uk work fname,lname,age,prof

#6.doctor prof fname,lname,age

#7.doctor and age below 40 fname,lname,age

#8.pilot prof fname,lname,age

#9.each prof count

#10. each location count

#1.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=data[3]
#     if age>'50':
#         print(data[1:5])

#2.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=data[3]
#     if '25'< age <'40':
#         print(data[1:5])

#3.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=data[3]
#     location=data[-1]
#     if location=='india' and age<'50':
#         print(data[1:4])

#3.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     location=data[-1]
#     if location=='india':
#         print(data[1:5])
#4.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=data[3]
#     location=data[-1]
#     if location=='india' and age<'50':
#         print(data[1:4])

#5.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=data[3]
#     location=data[-1]
#     if location=='uk':
#         print(data[1:5])


#6.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     prof=data[4]
#     if prof=='Doctor':
#         print(data[1:4])

#7.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age = data[3]
#     prof=data[4]
#     if prof=='Doctor' and age <'40':
#         print(data[1:4])

#8.

# f=open("C:/Users/richi/Downloads/customer1.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     prof=data[4]
#     if prof=='Pilot':
#         print(data[1:4])

#9.

# f = open("C:/Users/richi/Downloads/customer1.txt", 'r')
# dic={}
# for i in f:
#     data = i.rstrip('\n').split(',')
#     prof=data[4]
#     if prof not in dic:
#         dic[prof]=1
#     else:
#         dic[prof]+=1
# print(dic)

#9

f = open("C:/Users/richi/Downloads/customer1.txt", 'r')
dic={}
for i in f:
    data = i.rstrip('\n').split(',')
    prof=data[4]
    if prof not in dic:
        dic[prof]=1
    else:
        dic[prof]+=1
for k,v in dic.items():
    print(k,":",v)

#10

f = open("C:/Users/richi/Downloads/customer1.txt", 'r')
dic={}
for i in f:
    data = i.rstrip('\n').split(',')
    loc=data[-1]
    if loc not in dic:
        dic[loc]=1
    else:
        dic[loc]+=1
for k,v in dic.items():
    print(k,":",v)

