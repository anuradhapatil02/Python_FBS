# Write a program to check if person is eligible to marry or not (male age >=21 and
# female age>=18)

gender=input("Enter Gender (Male/Female):")
age=int(input("Enter age:"))
if (gender=='male'):
    if age>=21:
        print("Eligible for marriage.")
    else:
        print("Not eligible.")
elif (gender=='Female'):
    if age>=18:
        print("Eligible for marriage.")
    else:
        print("Not eligible.")
else:
    print("Invalid gender entered")