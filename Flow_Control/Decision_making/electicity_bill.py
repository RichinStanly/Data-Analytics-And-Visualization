#calculate electricity bill
#units
#first 100 units  ====>free
#101-200 units  ====>1 unit 5rs
#above 200 units  ===>1 units 10 rs

unit=int(input("Enter the unit: "))
if(unit<=100):
    print("free")
elif(unit>100)&(unit<=200):
    bill=(unit-100)*5
    print("bill is ",bill)
else:
    bill=(100*5)+((unit-200)*10)
    print("bill is ",bill)
