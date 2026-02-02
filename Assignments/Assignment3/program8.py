# Write a program to prompt user to enter userid and password. After verifying
# userid and password display a 4 digit random number and ask user to enter the
# same. If user enters the same number then show him success message otherwise
# failed. (Something like captcha)

import random

# 1. Setup Stored Credentials
stored_id = "user01"
stored_pass = "secure123"

# 2. User Input for Login
user_id = input("Enter UserID: ")
password = input("Enter Password: ")

# 3. Step 1: Verify Credentials
if user_id == stored_id and password == stored_pass:
    print("\n--- Login Verified ---")
    
    # Generate a random 4-digit number (1000 to 9999)
    captcha = random.randint(1000, 9999)
    print(f"Your verification code is: {captcha}")
    
    # 4. Step 2: Captcha Verification
    user_captcha = int(input("Enter the code shown above: "))
    
    if user_captcha == captcha:
        print("Success! Verification complete.")
    else:
        print("Failed! Incorrect verification code.")
        
else:
    print("Login Failed! Incorrect UserID or Password.")
