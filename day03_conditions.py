age = int(input("Please enter your age: "))
years_left = 18 - age

if age >= 18:
    print("You can get a driver's license.")
elif years_left == 1:
    print(f"You need to wait 1 more year.")
else:
    print(f"You need to wait {years_left} more years.")





