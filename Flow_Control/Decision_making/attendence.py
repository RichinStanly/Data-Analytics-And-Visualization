# A student will not be allowed to sit in exam if his/her attendence is less than 75%.
# Take following input from user
# Number of classes held
# Number of classes attended.
# And print
# percentage of class attended
# Is student is allowed to sit in exam or not.

total_class=int(input("Enter total number of class:  "))
class_attend=int(input("Enter no of class attended:  "))
per=class_attend/total_class*100
print("percentage is ",per,"%")
if(per>=75):
    print("Can attend exam")
else:
    print("can't attend exam")
