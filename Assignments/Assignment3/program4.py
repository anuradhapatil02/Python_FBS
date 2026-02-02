# If the sum of two sides is equal to the third (e.g., 2, 3, and 5), the "triangle" would just be a flat, straight line. To have an actual shape with an area, the sum must be strictly greater than the third side.



a=float(input('Enter first side:'))
b=float(input('Enter second side:'))
c=float(input('Enter third side:'))

if(a+b>c and b+c>a and a+c>b):
    print('The triangle is valid.')
else:
    print('The triangle is invalid.')