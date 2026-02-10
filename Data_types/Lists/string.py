#vowels count

string = 'luminartechnolab'
# count = 0
# for i in string:
#     if i in 'aeiou':
#         count += 1
# print(count)
vowels='aeiouAEIOU'
lst=[]
for i in string:
    if i in vowels:
        lst.append(i)
print(lst)
print(len(lst))
