# WAP to calculate total salary of employee based on basic, da=10% of basic,
# ta=12% of basic, hra=15% of basic.
# Taking  input 
basic = float(input("Enter Basic Salary: "))


da = basic * 0.10   # 10% of basic
ta = basic * 0.12   # 12% of basic
hra = basic * 0.15  # 15% of basic


total_salary = basic + da + ta + hra

# Displaying the breakdown
print(f"\n--- Salary Breakdown ---")
print(f"Basic Salary: {basic}")
print(f"DA (10%):     {da}")
print(f"TA (12%):     {ta}")
print(f"HRA (15%):    {hra}")
print(f"------------------------")
print(f"Total Salary: {total_salary:.2f}")
