start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

for num in range(start, end + 1):
    temp = num
    n = len(str(num))
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** n
        temp //= 10

    if total == num:
        print("is armstrong number :",num)
