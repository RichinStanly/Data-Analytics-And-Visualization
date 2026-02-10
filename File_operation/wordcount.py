f = open('sample_data', 'r', encoding='utf-8')

dic={}
for i in f:
    data=i.rstrip('\n').split(' ')
    print(data)
    for j in data:
      if j not in dic:
          dic[j] = 1
      else:
        dic[j]+= 1
print(dic)