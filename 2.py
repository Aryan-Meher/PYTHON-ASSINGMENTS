correct_username = "Batman"
correct_password = "batDada4242"

username = input("Enter Username: ")
password = input("Enter Password: ")

if username == correct_username:
    if password == correct_password:
        print("Login Successful!")
    else:
        print("Incorrect Password!")
else:
    print("Invalid Username!")