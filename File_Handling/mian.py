#f=open("student_data.txt","w") 
#f.write("name = arpit")
#f.write("\nage = 22")
#f.write("\ncity = katni")
#f.close()
#print("create file successfully")


#f=open("student_data.txt","a") 
#f.write("\nname = arpit")
#f.write("\nage = 22")
#f.write("\ncity = katni")
#f.close()
#print("create file successfully")


f=open("student_data.txt","r") 
x=f.readlines()
for i in range(0,8):
    print(x[i])
f.close()
print("create file successfully")