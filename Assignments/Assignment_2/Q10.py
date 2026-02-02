# Write a program to reverse three-digit number.
num = int(input("Enter a 3-digit number: ")) 
hundreds = num // 100          
tens = (num // 10) % 10        
units = num % 10               
reverse = (units * 100) + (tens * 10) + hundreds
print(f"Reversed Number: {reverse}")
