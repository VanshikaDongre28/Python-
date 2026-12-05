unit=int(input("enter unit :"))
if unit <= 100:
    bill= unit*5
    print("your bill is=",bill)
else:
    bill= (100*5)+((unit-100)*8)
    print(" your bill is =", bill )