#dic={}
#splilt list
#district=data[0]
#temp=data[1]
#if district not in list
#district = temp
#if has value in dic
#old=dic[district]
#if temp>old:
#update temp

f = open("C:/Users/richi/Downloads/temper.unknown", 'r')
dic = {}

for i in f:
    data = i.strip().split(',')
    district = data[0]
    temp = data[1]
    if district not in dic:
        dic[district] = temp
    else:
        old = dic[district]
        if temp > old:
            dic[district] = temp
for k,v in dic.items():
    print(k,":",v)