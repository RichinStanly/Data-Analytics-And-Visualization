# Length ≥ 8 characters.
# Contains at least one digit.

password=input("Enter the password: ")
no = 0
digit= 0
for i in password:
    no+=1
    if ('0'<=i<='9'):
        digit = 1
if (no>=8) & (digit):
    print("valid")
else:
    print("not valid")