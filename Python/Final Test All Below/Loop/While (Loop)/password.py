secret_password = "Harvard"
guess = input("Enter password:")

while guess != secret_password:
        print("Access Denied. Wrong password")
        guess = input("Try again: ")

#else: Bỏ hoặc có cũng được
print("Access Granted. Welcome, Professor")