num = [1, 2, 3]

for i in num:
    for j in num:
        for k in num:
            if i != j and j != k and i != k:
                print([i, j, k])
