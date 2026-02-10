#calculate age

#current year
#current month
#current date

#birth_year
#birth_month
#birth_date
#age

current_year=int(input("Enter Current year: "))
current_month=int(input("Enter current month: "))
current_date=int(input("Enter current date: "))

birth_year=int(input("Enter birth year : "))
birth_month=int(input("Enter birth month: "))
birth_date=int(input("Enter birth day: "))

if(current_year>birth_year)&(current_month>birth_month)&(current_date>=birth_date):
    age=current_year-birth_year
    print("age is",age)
else:
    age=(current_year-1)-birth_year
    print("age is",age)
