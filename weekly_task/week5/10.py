word = ["apple", "banana", "cherry", "date", "elder berry"]
skip= ["banana", "date"]

for i in word:
    if i in skip:
        continue
    print(i)
