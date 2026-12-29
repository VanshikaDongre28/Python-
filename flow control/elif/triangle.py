side1= int(input(" enter the first value "))
side2= int(input(" enter the second value "))
side3= int(input(" enter the third value "))
if side1==side2!=side3  or side1==side3!=side2 or side2==side3!=side1:
    print (" isoscelated triangle")
elif side1==side2==side3:
    print ("equilatral triangle")
elif side1!=side2!=side3:
     print (" scalene triangle")

