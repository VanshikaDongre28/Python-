#11. Employee Salary Bonus
#Take salary and years of experience. Less than 2 years → 5%; 2–5 → 10%; 6–10 → 15%; More than 10
#→ 20%. Bonus = Salary × BonusRate / 100; Final Salary = Salary + Bonus.
Salary=int(input("enter salary"))
experience =int(input(" enter your experience"))
if experience <= 2 :
    Bonus = Salary * 5 / 100 
    final_salary=  Salary + Bonus 
    print(f" your bonus is {Bonus}")
    print(f" your final salary is {final_salary}")
elif experience <=5 :
    Bonus = Salary * 10 / 100 
    final_salary=  Salary + Bonus 
    print(f" your bonus is {Bonus}")
    print(f" your final salary is {final_salary}")
elif experience <=10 :
    Bonus = Salary * 15/ 100 
    final_salary=  Salary + Bonus 
    print(f" your bonus is {Bonus}")
    print(f" your final salary is {final_salary}")
else:
    Bonus = Salary * 20/ 100 
    final_salary=  Salary + Bonus 
    print(f" your bonus is {Bonus}")
    print(f" your final salary is {final_salary}")











