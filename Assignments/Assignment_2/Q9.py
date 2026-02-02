# Write a program to swap two numbers without using third variable.
# a = 5
# b = 10
# a, b = b, a
# print(f"a is {a}, b is {b}") 

# Taking input
a = int(input("Enter first number a: ")) 
b = int(input("Enter second number b: ")) 
# Swapping logic
# a = a + b  
# b = a - b  
# a = a - b  
a = a ^ b
b = a ^ b
a = a ^ b

print(f"After swapping: a = {a}, b = {b}")



