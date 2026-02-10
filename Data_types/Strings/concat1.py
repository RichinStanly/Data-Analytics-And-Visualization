# String concatenation using + operator

str1="Python"
str2=" Programming"
print(str1+str2)

# String concatenation using join() method
x = "Luminar"
y = "TechnoLab"
print("".join([x, y]))
print("_".join([x, y]))
print(" ".join([x, y]))

# String concatenation using % operator
a="Hello"
b="Welcome"
print("%s%s" %(a, b))
print("%s_%s" %(a, b))
print("%s* * *%s" %(a, b))

# String concatenation using format() method
p = "Hello"
q = "Friends"
r = "Welcome"
print("{}{}{}".format(p ,q, r))
print("{}_{}_{}".format(p ,q, r))
print("{} {}".format(p ,q))
print(p,q)
