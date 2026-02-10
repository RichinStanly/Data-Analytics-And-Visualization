# An identifier is valid if it starts with a letter (a-z, A-Z) or an underscore (_) followed by zero or more letters,
# underscores, or digits (0-9).
string = input("Enter the string: ")
char = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_'
valid = 1
for i in string:
    if i not in char:
        valid = 0
        break
if valid:
    print("valid")
else:
    print("not valid")
