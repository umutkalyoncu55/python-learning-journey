# Task 1: Age check

age = int(input("Please enter your age: "))
years_left = 18 - age

if age >= 18:
    print("You can get a driver's license.")
elif years_left == 1:
    print(f"You need to wait 1 more year.")
else:
    print(f"You need to wait {years_left} more years.")

# Task 2: Number check

number = int(input("Please enter a number: "))

if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# Task 3: Login check

correct_username = "admin"
correct_password = "python123"

while True:
    username = input("Please enter your username: ")
    password = input("Please enter your password: ")
    
    if username == correct_username and password == correct_password:
        print("Login successful.")
        break
    else:
        print("Invalid username or password. Please try again.\n")
        
    
    
