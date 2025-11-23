print("=== Problem 8: Character Analysis Tool ===")
text = input("Enter string: ")

uppercase = 0
lowercase = 0
digits = 0
spaces = 0

for char in text:
    if char == '.':
        break
    
    if char.isupper():
        uppercase += 1
    elif char.islower():
        lowercase += 1
    elif char.isdigit():
        digits += 1
    elif char == ' ':
        spaces += 1
    # Skip special characters (don't count them)

print(f"Uppercase: {uppercase}")
print(f"Lowercase: {lowercase}")
print(f"Digits: {digits}")
print(f"Spaces: {spaces}")