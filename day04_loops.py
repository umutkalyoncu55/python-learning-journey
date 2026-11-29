#Task 1: Countdown

count = 20
while count >= 1:
    print(count)
    count -= 2
print("Liftoff!")

#Task 2: Multiplication Table

number = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

#Task 3: Sum and Average

count = 5
total = 0
for i in range(count):
    num = int(input("Enter a number: "))
    total += num
print(f"The total sum is: {total}")
print(f"The average is: {total / count}")

#Task 4: Login System

correct_username = "admin"
correct_password = "password123"
attempt = 3
while attempt > 0:
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break
    else:
        attempt -= 1
        if attempt == 2:
            print("Incorrect credentials. You have 2 attempts left.")
        elif attempt == 1:
            print("Incorrect credentials. You have 1 attempt left.")
        else:
            print("Incorrect credentials. You have no attempts left. Access denied.")
   
