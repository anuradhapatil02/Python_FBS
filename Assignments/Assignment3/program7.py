# Write a program to check if user has entered correct userid and password.
correct_userID="Anu#1902"
correct_password="password@19"

user_ID=input("Enter userID:")
password=input("Enter Password:")
if(user_ID==correct_userID and password==correct_password):
    print("Login Successfully!")
else:
    print("Login Failed! Invalid credentials.")