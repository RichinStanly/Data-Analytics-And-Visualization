# Write a Python program to generate all possible valid identifiers of length n, where n is provided by the user.
# Also take n values from user.
# Then create possible identifiers.

n = int(input("Enter length: "))
i = 1
identifier = ''
char = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_'
while (i <= n):
    index = (n * i) % len(char)
    identifier += char[index]
    i += 1
print("Identifier:", identifier)
