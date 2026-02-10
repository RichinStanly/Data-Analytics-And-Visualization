#method_1

#var=[print range]

#1 to 10 elements

# lst=[i for i in range(1,11)]
# print(lst)

#10 to 30

# lst=[i for i in range(10,31)]
# print(lst)

# lst=[(i,i**2) for i in range(1,11)]
# print(lst)

#Method_2

#var=[print range condition]

# lst=[i for i in range(2,21) if i%2==0]
# print(lst)


#odd numbers in range of 1 - 50
# lst=[i for i in range(1,51) if i%2==1]
# print(lst)

#1 to 30 even square

lst=[(i,i**2) for i in range(1,31) if i%2==0]
print(lst)
