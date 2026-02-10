#empty list 1 to 20 elements
#list ==>cube

lst = []
lst1 = []

for i in range(1, 21):
    lst.append(i)
for j in lst:
    lst1.append(j ** 3)

print("list:", lst)
print("Cubes list:", lst1)
