#1.
# f = open("C:/Users/richi/Downloads/customer1.txt", 'r')
# dic={}
# for i in f:
#     data = i.rstrip('\n').split(',')
#     prof = data[4]
#     age = data[3]
#     if prof not in dic:
#         dic[prof] = age
#     else:
#         old = dic[prof]
#         if age > old:
#             dic[prof] = age
# for k, v in dic.items():
#     print(k, ":", v)


#2.

f = open("C:/Users/richi/Downloads/customer1.txt", 'r')
dic = {}

for i in f:
    data = i.strip().split(',')
    loc = data[-1]
    age = data[3]

    if loc not in dic:
        dic[loc] = age
    else:
        if age < dic[loc]:
            dic[loc] = age

for k, v in dic.items():
    print(k, ":", v)
