# Create a simple marksheet program
# Input marks of 5 subjects
# Calculate average
# Print the grade based on average marks

sub1=int(input("Enter mark of subject1: "))
sub2=int(input("Enter mark of subject2: "))
sub3=int(input("Enter mark of subject3: "))
sub4=int(input("Enter mark of subject4: "))
sub5=int(input("Enter mark of subject5: "))
total=sub1+sub2+sub3+sub4+sub5
average = total / 5
print("Total Marks =",total)
print("Average Marks =",average)
if average >= 90:
    print("Grade: A+")
elif average >= 80:
    print("Grade: A")
elif average >= 70:
    print("Grade: B")
elif average >= 60:
    print("Grade: C")
elif average >= 50:
    print("Grade: D")
else:
    print("Grade: F (Fail)")
