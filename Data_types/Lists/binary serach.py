#Binary Search

#1.Sort the given list
#[1,2,3,4,6,7,10,12,15]
#low                upper
#2. 2 variable declare

#low=0
#upper=len(lst)-1
#3. Calculate mid
#mid=(low+upper)//2
# 3condition
#A.elements>lst[mid]
     #low=mid+1
#B.elements<lst[mid]
     #upper=mid-1
#C. elements==lst[mid]
     #element found

lst = [4, 6, 1, 10, 15, 12, 7, 3, 2]
element = int(input("Enter the element: "))
lst.sort()
low = 0
upper = len(lst) - 1
flag=0

while low <= upper:
    mid = (low + upper) // 2
    if element>lst[mid]:
        low=mid+1
    elif element<lst[mid]:
        upper=mid-1
    elif element==lst[mid]:
        flag=1
        break
if(flag>0):
    print("Element found")
else:
    print("Not found")