n=int(input("enter any number:"))
pro=1
while n>0:
    rem=n%10
    if rem%2==1:
        pro= pro*rem
    n=n/10
    