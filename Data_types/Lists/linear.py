
lst=[1,6,9,2,4,10,15,20,12,15,18,30]
element=int(input("Enter an element: ")) #10
flag=0

for i in lst: #1 6 9 2 4 10
    if (i==element):#1==10 6==10 9==10 2==10 4==10 10==10
        flag=1
if(flag>0):
    print("Found")
else:
    print("Not Found")

#Linear search Algorithm
#High Time complexity
#we use binary search to overcome drawback