#Write a program to swap two numbers using third variable.
# Taking input 
a = input("Enter first number a: ")
b = input("Enter second number b: ")
print(f"\nBefore swapping: a = {a}, b = {b}")
# Swapping using a third variable 
temp = a
a = b
b = temp
print(f"After swapping:  a = {a}, b = {b}")
