n=int(input("inter any number:"))
counteven=0 
while n>0:
    rem=n%10
    if rem%2==0:
       counteven+=1
    n=n//10 
print(counteven)