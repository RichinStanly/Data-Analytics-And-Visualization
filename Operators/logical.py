#Logical Operators

#1.AND -----&
#2.OR ------| ===>pipe symbol
#3.XOR------^

#AND
#0  0  = 0
#0  1  = 0
#1  0  = 0
#1  1  = 1

#OR
#0  0  = 0
#0  1  = 1
#1  0  = 1
#1  1  = 1

#XOR
#0  0  = 0
#0  1  = 1
#1  0  = 1
#1  1  = 0

# num1=2
# num2=4
# print(num1&num2)
#output===>0

# num1=4
# num2=4
# print(num1&num2)
# output====>4


# num1=6
# num2=5
# print(num1&num2)
# output====>4

#2 ===> 0 0 1 0
#4 ===> 0 1 0 0

#AND    0 0 0 0  ===>0


#4 ===> 1 1 0 0
#4 ===> 1 1 0 0
#       0 1 0 0 ===>4


#0 0 0 0
#0 0 0 1
#0 0 1 0
# 0 0 1 1
# 0 1 0 0
# 0 1 0 1


#num1=7   0 1 1 1
#num2=6   0 1 1 0
#         0 1 1 1
