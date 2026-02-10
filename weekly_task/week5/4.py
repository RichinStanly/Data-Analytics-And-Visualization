numbers = [1,-3,4,2,4,9,6,-2,7]
total = 0
for i in numbers:
    if i < 0:
        continue
    total += i
print("Sum of positive numbers:", total)
