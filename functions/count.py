# num = 12345
# 5
#
# num//10
# 12345//10 = 1234


def count_digits(num):
    count = 0
    while num > 0:
        num = num // 10
        count += 1
    return count
num=int(input("enter the numbers :"))
print("count of given number is", count_digits(num))