# Task 1: Favorite cities

cities = ["New York", "Los Angeles", "Houston"]
cities.append("Chicago")
cities.remove("Houston")

number = 1
for city in cities:
    print(f"City {number}: {city}")
    number += 1

total_cities = len(cities)
print(f"Total number of cities: {total_cities}")


# Task 2: Grade calculator

grades = []

for i in range(5):
    grade = int(input("Enter grade: "))
    grades.append(grade)

max_grade = max(grades)
min_grade = min(grades)
grade_count = len(grades)
average = sum(grades) / grade_count

print(f"Your grades: {grades}")
print(f"Maximum grade: {max_grade}")
print(f"Minimum grade: {min_grade}")
print(f"Total number of grades: {grade_count}")
print(f"Average grade: {average}")


# Task 3: Shopping list

shopping_list = []

while True:
    item = input("Add an item (type 'done' to finish): ")

    if item == "done":
        break
    elif item in shopping_list:
        print(f"'{item}' is already in your list!")
    else:
        shopping_list.append(item)

shopping_list.sort()
print("\nYour shopping list:")
for item in shopping_list:
    print(f"- {item}")
print(f"You have {len(shopping_list)} items.")