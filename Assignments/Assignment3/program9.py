
# Input 5 subject marks from user and display grade(eg.First class,Second class ..)

sub1=float(input("Enter marks for subject1:"))
sub2=float(input("Enter marks for subject2:"))
sub3=float(input("Enter marks for subject3:"))
sub4=float(input("Enter marks for subject4:"))
sub5=float(input("Enter marks for subject5:"))
total=sub1+sub2+sub3+sub4+sub5
percentage=(total/500)*100
print(f'Percentage:{percentage}')
if percentage >=75:
    print("Grade: Distinction")
elif percentage >=60:
    print("Grade: First Class")
elif percentage >=50:
    print("Grade: Second Class")
elif percentage >=35:
    print("Grade: Pass Class")
else:
    print("Grade: Fail")
