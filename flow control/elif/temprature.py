tem=int(input("enter temperature: " ))
if tem<=0:
    print("freezing weather: ")
elif tem>0 and tem<=10:
    print (" very cold ")
elif tem>10 and tem<=20:
    print("cold ")
elif tem>20 and tem<=30:
    print("normal")
elif tem>30 and tem<=40:
    print("hot")
else:
    print("very hot")