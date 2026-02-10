f = open('data_demo', 'r')
f1 = open('demo2', 'w')

for i in f:
    f1.write(i)
