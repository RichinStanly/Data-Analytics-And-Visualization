
#odd numbers cube

lst=[1,2,3,4,5,6,7,8,9,10]
f=list(filter(lambda num1:num1%2==1,lst))
f1=list(map(lambda num:num**3,f))
print(f1)
