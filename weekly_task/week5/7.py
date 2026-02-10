string = ["a", "abc", "defg", "hi", "jkl"]
for i in string:
    if len(i) < 3:
        continue
    print(i)
