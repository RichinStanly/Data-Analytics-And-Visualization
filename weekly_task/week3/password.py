password = input("Enter your password: ")

upper = False
lower = False
digit = False
special = False

if len(password) >= 8:
    for char in password:
        if char.isupper():
            upper = True
        elif char.islower():
            lower = True
        elif char.isdigit():
            digit = True
        elif char in "!@#$%^&*()-_+=<>?/\\|{}[]~":
            special = True

    if upper and lower and digit and special:
        print("Valid Password")
    else:
        print("Invalid Password .must contain:")
        if not upper:
            print("- At least one uppercase letter")
        if not lower:
            print("- At least one lowercase letter")
        if not digit:
            print("- At least one digit")
        if not special:
            print("- At least one special character")
else:
    print("Invalid Password . Minimum 8 characters required.")
