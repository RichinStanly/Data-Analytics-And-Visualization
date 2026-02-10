#4 subject mark
#total marks
#180  A+
#160-179  A
#140-159  B+
#120-139  B
#100-119  C+
#bellow 100 fail
from pickle import encode_long

sub1=int(input("Enter subject1 mark: "))
sub2=int(input("Enter subject2 mark: "))
sub3=int(input("Enter subject3 mark: "))
sub4=int(input("Enter subject4 mark: "))
total=sub1+sub2+sub3+sub4
print("total marks= ",total)
if(total>=180):
    print("A+")
elif(total>=160):
    print("A")
elif(total>=140):
    print("B+")
elif(total>=120):
    print("B")
elif(total>=100):
    print("C+")
else:
    print("fail")