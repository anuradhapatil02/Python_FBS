# Write a program to check whether the triangle is equilateral, isosceles or scalene
# triangle.

# Equilateral: All three sides are equal in length, and all three angles are 60°. 
# Isosceles: Exactly two sides are equal in length, and the angles opposite those sides are also equal.
# Scalene: All three sides have different lengths, and all three angles are different

a=float(input('Enter first side:'))
b=float(input('Enter second side:'))
c=float(input('Enter third side:'))
if(a+b>c and b+c>a and a+c>b):
    if(a==b==c):
        print('Equilateral Triangle')
    elif(a==b or b==c or c==a):
        print('Isosceles Triangle')
    else:
        print('Scalene Triangle')
else:
    print('Enter valid sides of triangle.')