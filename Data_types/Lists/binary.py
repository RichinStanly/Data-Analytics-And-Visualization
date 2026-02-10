lst = [4, 6, 1, 10, 15, 12, 7, 3, 2]
element = int(input("Enter the element: "))
lst.sort()
low = 0
upper = len(lst) - 1
flag=0

while low <= upper:
    mid = (low + upper) // 2
    if element == lst[mid]:
        print("Found")
        flag=1
        break
    elif element < lst[mid]:
        upper = mid - 1
    else:
        low = mid + 1

if flag==0:
    print("Not found")
