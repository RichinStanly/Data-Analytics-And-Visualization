employee = ["Neethu", "Anu", "Vipin","Vinay" ,"Rahul"]
print("Our list is :",employee)

#Using insert() method
employee.insert(0,"Teena")
print(employee)

#usimg append method
employee.append("Sooraj")
print(employee)

#using extend() method
employee.extend(["Albin", "Helta", "Arya"])
print(employee)

# using del keyword
# del employee[0]
del employee[0:3]
print(employee)

employee.remove("Sooraj")
# employee.remove("Python")     value error
print(employee)


employee.clear()
print(employee)

del employee
print(employee)