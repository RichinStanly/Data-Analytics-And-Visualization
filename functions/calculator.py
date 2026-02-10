def addition(x, y):
    return x+y
def subtraction(x, y):
    return x-y
def multiplication(x, y):
    return x*y
def division(x, y):
    return x/y

print("A.Addition")
print("B.Subtraction")
print("C.Multiplication")
print("D.Division")
num1 = int(input("Enter the first number :"))
num2 = int(input("Enter the second number :"))
choice = input("Enter your choice  :")
if choice == "A" or choice=="a":
    print("sum =",addition(num1, num2))
elif choice == "B" or choice=="b":
    print("sub =", subtraction(num1, num2))
elif choice == "C" or choice=="c":
    print("multiplication =",multiplication(num1 ,num2))
elif choice=="D" or choice=="d":
    print("division =",division(num1, num2))
else:
    print("invalid choice")