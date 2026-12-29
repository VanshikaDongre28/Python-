l=[1,2,3,4,5,6,7,8]
odd=1
even=1
for i in l[2:8]:
    if i%2==0:
        even=i*even
    else:
        odd=i*odd
print(odd)
print(even)
