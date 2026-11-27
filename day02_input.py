name = input("What is your name? ")
age = int(input("How old are you? "))
height = float(input("What is your height in meters? "))
city = input("What city do you live in? ")
print(f"Hello, {name}!")
print(f"Next year, you will be {age + 1} years old.")
print(f"Your height is {height} meters.")
print(f"You live in {city}")
is_learning = True
print(type(name), type(age), type(height), type(city), type(is_learning))


