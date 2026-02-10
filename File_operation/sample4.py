# f=open("C:/Users/richi/Downloads/sample4.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=data[3]
#     if age>'23':
#         print(data)

#age equal to 21 fname,lname,age,phno
#chennai work fname,lname,age
#age above 23 and location chennai fname,lname,age,phne

# f=open("C:/Users/richi/Downloads/sample4.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=data[3]
#     if age=='21':
#         print(data[1:5])

#
# f=open("C:/Users/richi/Downloads/sample4.txt",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     work=data[5]
#     if work =='Chennai':
#         print(data[1:4])

f=open("C:/Users/richi/Downloads/sample4.txt",'r')
for i in f:
    data=i.rstrip('\n').split(',')
    age=data[3]
    work = data[5]
    if age>'23' and work=='Chennai':
        print(data[1:5])