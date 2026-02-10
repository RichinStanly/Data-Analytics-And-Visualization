#wordcount problem

line='cat dog mango rat cat cat dog bag mango rat rat bat'

#key      value
#cat =3
#dog=2
#mango=2
#rat=3
#bat=1

#split() function

data=line.split(' ') #list
# print(data)


dic={}
for i in data:
    if i in dic:
        dic[i] += 1
    else:
        dic[i] = 1
print(dic)