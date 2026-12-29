D={
    'name':'vanshika',
    'Age':20,
    'city':'Indore',
    'state':'MP',
    'Roll':654123987023
}
#print(D)
#print(len(D))
#del D['state']
#print(D)
for i in D.items(): 
    print(i)
for x,y in D.items():
    print(x,y)

#D.pop('Age')
#print(D)
  
D.popitem()
print(D)



print("=======================\t============\n")
D.clear()
print(D)
