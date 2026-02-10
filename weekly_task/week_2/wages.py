#wages

age = int(input("Enter age: "))
sex = input("Enter sex (M/F): ")
days = int(input("Enter number of working days: "))

per_day = 0
if (age >= 18) and (age < 30):
    if sex == 'M':
        per_day = 700
    elif sex == 'F':
        per_day = 750
elif (age >= 30) and (age <= 40):
    if sex == 'M':
        per_day = 800
    elif sex == 'F':
        per_day = 850
else:
    print("Invalid age for wage criteria.")

if per_day > 0:
    total_wage = per_day * days
    print("Wage per day:", per_day)
    print("Total wage for", days, "days is:", total_wage)
