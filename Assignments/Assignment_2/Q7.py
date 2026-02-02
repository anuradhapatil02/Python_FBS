# Find the sum of three-digit number.
num = int(input("Enter a 3-digit number: "))

# Extract each digit
hundreds = num // 100          
tens = (num // 10) % 10        
units = num % 10              

total_sum = hundreds + tens + units

print(f"Sum of digits: {total_sum}")
