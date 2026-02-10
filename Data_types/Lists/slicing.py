#list slicing

lst=[1,6,2,10,17,12,30,34,20,25,40,100,75]

print(lst[3])
print(lst[5])
print(lst[0])


print(lst[2:7]) #slicing
print(lst[3:6]) #slicing
print(lst[4:]) #from 4th index to end of list
print(lst[:5]) #index=0 to 4
print(lst[:]) #full list

#[start:stop:step]
print(lst[2:8:2]) #2,4,6 ==>[2,17,30]
print(lst[1:9:3]) #1,4,7
print(lst[3::2]) #start,step
print(lst[:9:3]) #stop,step
print(lst[::4]) #step
