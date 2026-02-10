#empty list ==>1 to 100 elements
#even ==>new list
#odd ===>new list

#3 list sum

list=[]
lst=[]
lst1=[]
for i in range(1,101):
    list.append(i)
    if(i%2==0):
        lst.append(i)
    else:
        lst1.append(i)
print("list is",list)
print("even =",lst)
print("odd =",lst1)
print("sum of list:",sum(list))
print("sum of even:",sum(lst))
print("sum of odd:",sum(lst1))