# A company decided to give bonus of 5% to employee if his/her year of service
# is more than 5 years.
# Ask user for their salary
# and year of service
# and print the net bonus amount.

name=input("Enter your name: ")
exp=int(input("Enter your experience: "))
sal=int(input("Enter your salary: "))
if(exp>5):
    bonus=sal*0.05
    print(name,"has bonus = ",bonus)
else:
    print(name,"has no bonus")
