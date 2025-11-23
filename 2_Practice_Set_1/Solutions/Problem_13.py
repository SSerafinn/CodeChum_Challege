print("=== Problem 13: String Concatenation and Comparison ===")
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

concatenated = str1 + str2
print(f"Concatenated: {concatenated}")

if len(str1) > len(str2):
    print(f"{str2} is shorter")
elif len(str1) < len(str2):
    print(f"{str1} is shorter")
else:
    print("Equal length")

if str1 < str2:
    print(f"{str1} comes first alphabetically")
else:
    print(f"{str2} comes first alphabetically")