# Write a program to check if given 3 digit number is a palindrome or not.

num=int(input("Enter the three digit number:"))
first_digit=num//100
last_digit=num%10
if(first_digit==last_digit):
    print(f'{num} is a palindrome.')
else:
    print(f"{num} is not a Palindrome.")