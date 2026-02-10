# string = 'luminartechnolab'
# count = len([i for i in string if i in 'aeiou'])
# print(count)


# string = 'luminartechnolab'
# vowels='aeiouAEIOU'
# count = len([i for i in string if i in vowels])
# print(count)

string = 'luminartechnolab'
vowels='aeiouAEIOU'
count = len([i for i in string if i not in vowels])
print(count)
