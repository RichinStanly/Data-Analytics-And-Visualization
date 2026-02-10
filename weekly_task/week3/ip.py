a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

for i in range(5):
    d = d + 1
    if d > 255:
        d = 0
        c = c + 1
        if c > 255:
            c = 0
            b = b + 1
            if b > 255:
                b = 0
                a = a + 1

    print(str(a) + "." + str(b) + "." + str(c) + "." + str(d))

