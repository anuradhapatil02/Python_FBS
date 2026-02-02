
# Write a program to accept an integer amount from user and tell minimum
# number of notes needed for representing that amount.
amount = int(input("Enter the amount: "))

# For 500 notes
n500 = amount // 500
amount = amount % 500

# For 200 notes
n200 = amount // 200
amount = amount % 200

# For 100 notes
n100 = amount // 100
amount = amount % 100

# For 50 notes
n50 = amount // 50
amount = amount % 50

# For 10 notes
n10 = amount // 10
amount = amount % 10
total_notes = n500 + n200 + n100 + n50 + n10 + amount 

print(f"500 notes: {n500}")
print(f"200 notes: {n200}")
print(f"100 notes: {n100}")
print(f"50 notes: {n50}")
print(f"10 notes: {n10}")
print(f"1 notes: {amount}")
print(f"Total notes needed: {total_notes}")

