#WAP to calculate area of triangle and rectangle
# Area of Rectangle
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))
rect_area = length * width
print(f"Area of Rectangle: {rect_area}")

# Area of Triangle
base = float(input("\nEnter base of triangle: "))
height = float(input("Enter height of triangle: "))
tri_area = 0.5 * base * height
print(f"Area of Triangle: {tri_area}")
