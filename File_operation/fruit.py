f = open('fruit', 'r')
f1 = open('apple', 'w')

for i in f:
    if 'apple' not in i:
      f1.write(i)