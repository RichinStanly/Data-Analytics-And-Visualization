#map

#filter

#lst=[1,2,3,4,5,6,7,8,9,10]  f(x) ==>[1,4,9,16,25,36,49,64,81,100]

# lst=[1,2,3,4,5,6,7,8,9,10]
# lst1=[]
# for i in lst:
#     lst1.append(i**2)
# print(lst1)

# lst=[1,2,3,4,5,6,7,8,9,10]
# lst1=[]
# for i in lst:
#     if i%2==0:
#         lst1.append(i)
# print(lst1)

#map
# lst=[1,2,3,4,5]
#var=list(map(fn,iterable))

#filter

#var=list(filter(fn,iterable))

#map
# lst=[1,2,3,4,5,6,7,8,9,10]
# def square(num):
#     return num**2
# f=list(map(square,lst))
# print(f)

# lst=[1,2,3,4,5,6,7,8,9,10]
# f=list(map(lambda num:num**2,lst))
# print(f)

#filter

lst=[1,2,3,4,5,6,7,8,9,10]

f=list(filter(lambda num:num%2==0,lst))
print(f)