# Accept age of five people and also per person ticket amount and then calculate total
# amount to ticket to travel for all of them based on following condition :
# a. Children below 12 = 30% discount
# b. Senior citizen (above 59) = 50% discount
# c. Others need to pay full.
# Accept base ticket amount
base_price = float(input("Enter the ticket amount per person: "))
total_amount = 0
# Person 1
age1 = int(input("Enter age of Person 1: "))
if age1 < 12:
    total_amount += base_price * 0.70  # 30% discount
elif age1 > 59:
    total_amount += base_price * 0.50  # 50% discount
else:
    total_amount += base_price

# Person 2
age2 = int(input("Enter age of Person 2: "))
if age2 < 12:
    total_amount += base_price * 0.70
elif age2 > 59:
    total_amount += base_price * 0.50
else:
    total_amount += base_price

# Person 3
age3 = int(input("Enter age of Person 3: "))
if age3 < 12:
    total_amount += base_price * 0.70
elif age3 > 59:
    total_amount += base_price * 0.50
else:
    total_amount += base_price

# Person 4
age4 = int(input("Enter age of Person 4: "))
if age4 < 12:
    total_amount += base_price * 0.70
elif age4 > 59:
    total_amount += base_price * 0.50
else:
    total_amount += base_price

# Person 5
age5 = int(input("Enter age of Person 5: "))
if age5 < 12:
    total_amount += base_price * 0.70
elif age5 > 59:
    total_amount += base_price * 0.50
else:
    total_amount += base_price
print(f"\nTotal Ticket Amount for all 5 people:Rs {total_amount:.2f}")

