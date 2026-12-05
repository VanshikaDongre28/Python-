a=int(input("enterr your salary"))
b=int(input("work exp"))
if 5>b:
    bonus=a*5/100
    final_salary=a+bonus
    print(f"bonus:{bonus}and salary{final_salary}")
else:
    bonus=a*12/100
    final_salary=a+bonus
    print(f"bonus:{bonus}and salary{final_salary}")

