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
elif number == 0:
    print("The number is zero")






