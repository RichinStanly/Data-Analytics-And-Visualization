num = int(input("Enter a number: "))
temp = num
n = len(str(num))
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** n
    temp //= 10

if total == num:
    print(" is an Armstrong number. :",num)
else:
    print("is not an Armstrong number.")
