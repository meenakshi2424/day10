c=int(input("Enter marks of subject 1: "))
java=int(input("Enter marks of subject 2: "))
python=int(input("Enter marks of su bject 3: "))
linux=int(input("Enter marks of subject 4:"))
DBMS=int(input("Enter marks of subject 5: "))
total=(c+java+python+linux+DBMS)

percentage=(total/6)
if percentage>=75:
    print("Grade Distinction")
elif percentage>=60:
    print("first class grade")
elif percentage>=50:
    print("second class grade")
elif percentage>=35:
    print("Pass")
else:
    print("Fail")