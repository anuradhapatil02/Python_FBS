# WAP to calculate selling price of book based on cost price and discount.
# Taking input from the user
cost_price = float(input("Enter the cost price of the book: "))
discount_percent = float(input("Enter the discount percentage (e.g., 10 for 10%): "))

# Calculating the discount amount
discount_amount = (cost_price * discount_percent) / 100

# Calculating the final selling price
selling_price = cost_price - discount_amount

#  the result
print(f"\nCost Price: {cost_price}")
print(f"Discount Amount: {discount_amount}")
print(f"Final Selling Price: {selling_price:.2f}")
