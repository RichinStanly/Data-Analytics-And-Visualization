

f=open('numbers','r')
lst=[]
for i in f:
    lst.append(int(i.rstrip('\n')))
print(lst)
print(sum(lst))






#rstrip()


# data='hello/n'
# data1=data.rstrip('/n')
# print(data1)