#find sum of all odd number 1 to 5
i=1
sum=0
while i<=5:
    if i%2==1:
        sum=sum+i
    i=i+1
print(sum)