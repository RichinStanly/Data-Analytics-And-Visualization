# Method_3
#more than one condition
#syntax
#var=[print1 if condition1 else print2 range]

#var=[print1 if condition 1 else print2 if condtion2 else print3 range]

#1 to 25 range even square odd cube

# lst=[(i,i**2) if%2==0 else (i,i**3) for i in range(1,26)]
# print(lst)

#1 to 15 range even ==> even ,odd ==>odd

# lst=['even' if i%2==0 else 'odd' for i in range(1,16)]
# print(lst)

#1-15 ==>small
#16-35 ==>medium
#above 35 ==>large

lst = ['small' if i < 15 else 'medium' if i < 35 else 'large' for i in range(1, 50)]
print(lst)

