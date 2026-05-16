name = input("Enter your name? ")
print("Hello, " + name)

password = input("Enter your password? ")
print("kindly confirm your password")
confirm_password = input("confirm password? ")
if confirm_password == password:
    print("password confirmed")
else:
    print("mismatch")


age = int(input("Enter your age"))
if age >= 18:
    print("eligible")
else:
    print("underage!!!")