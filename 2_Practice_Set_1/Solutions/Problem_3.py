print("=== Problem 3: String Reverser and Counter ===")
text = input("Enter string: ")

# Reverse the string
reversed_text = text[::-1]

# Count vowels
vowels = "aeiouAEIOU"
vowel_count = 0
for char in text:
    if char in vowels:
        vowel_count += 1

print(f"Reversed: {reversed_text}")
print(f"Vowels: {vowel_count}")