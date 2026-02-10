# swapping
x = int(input("Enter value of x: "))
y = int(input("Enter value of y: "))
print("Before swapping:")
print("x =", x)
print("y =", y)
x = x + y
y = x - y
x = x - y
print("After swapping:")
print("x =", x)
print("y =", y)
