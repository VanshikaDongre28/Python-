age= int(input("enter your age: "))
gender= str(input("enter your gender: "))
if age >=18  and   age<= 25 and  gender=='female' or gender=="Female":
    print(" eligible ")
elif gender=='male':
    print(" not sligible ")
else:
    print (" not eligible")