#Nested list

lst=[[101,'vinay','k',29,'bigdata',1500],
     [102,'arjun','p',27,'python',1250],
     [103,'amal','a',30,'python',1350],
     [104,'vipin','u',31,'bigdata',1600],
     [105,'naveen','g',30,'bigdata',1750],
     [106,'vineeth','r',30,'python',1350],]

# print(lst[3])

# for i in lst:
#     print(i)

#1. Age equal to 29 Data's collect
#
# for i in lst:
#     if i[3]==29:
#         print(i)

#2 .Age above 29 fname,lname,age,prof Data's collect


# for i in lst:
#     if i[3] > 29:
#         print(i[1], i[2], i[3], i[4])

#3.BIGDATA prof fname,lname,age

# for i in lst:
#     if i[4]=='bigdata':
#         print(i[1:4])

#4.python prof fname,age,salary

# for i in lst:
#     if i[4]=='python':
#         print(i[1::2])

#4.BIGDATA prof and,age above 29 fname,lname,age

# for i in lst:
#     if i[4]=='bigdata' and i[3]>29:
#         print(i[1:4])

#5 total salary

sum=0
for i in lst:
    sum+=i[5]
print(sum)