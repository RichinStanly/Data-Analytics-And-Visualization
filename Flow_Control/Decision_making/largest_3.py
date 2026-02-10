#Largest among 3 numbers

num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
num3=int(input("Enter third number: "))
if (num1>=num2)&(num1>num3):
    print("number1 is greatest")
elif (num2>=num1)&(num2>num3):
    print("number2 is greatest")
else:
    print("number3 is greatest")

