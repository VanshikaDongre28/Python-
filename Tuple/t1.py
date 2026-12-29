t =(10,20,30,40,50,60,70,80,90,100)
print(len(t))
print(max(t))
print(min(t))
n=int(input("enter any value: "))
print(t.count(n))
print(t.index(n))
for i in t:
    if i==n:
        print("value found")
    else:
        print("not found")