full_name = input("Enter your full name: ")
full_name = full_name.strip()
full_name = full_name.title()

parts = full_name.split()
first_initial = parts[0][0]
last_initial = parts[-1][0]

letters_only = full_name.replace(" ", "")
letter_count = len(letters_only)

print(f"Hello, {full_name}!")
print(f"Your initials: {first_initial}.{last_initial}.")
print(f"Your name has {letter_count} letters.")