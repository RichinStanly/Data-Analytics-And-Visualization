#1.Find all of the numbers from 1-1000 that are divisible by 7

#2.Find all of the numbers from 1-1000 that 3 in them

#3.count number of spaces in a string

#4.count number of vowels in a string

#5.find words in a list that are less than 3 character

string='practice list comprehension problem to drill your head'

#1.

# lst=[i for i in range(1,10001) if i%7==0 ]
# print(lst)

#2.

# lst=[i for i in range(1,10001) if '3' in str(i) ]
# print(lst)

#3.
# string1 = 'q w e r t y '
# count = len([i for i in string1 if i == ' '])
# print(count)

#4.
vowels='aeiouAEIOU'
count = len([i for i in string if i in vowels])
print(count)

#5.
word=[i for i in string.split() if len(i) <3]
print(word)