print("=== Problem 19: Palindrome Checker ===")
text = input("Enter string: ")

# Remove spaces and convert to lowercase
cleaned = ""
for char in text:
    if char != ' ':
        cleaned += char.lower()

# Check if palindrome
is_palindrome = True
length = len(cleaned)
for i in range(length // 2):
    if cleaned[i] != cleaned[length - 1 - i]:
        is_palindrome = False
        break

if is_palindrome:
    print("Palindrome")
else:
    print("Not a palindrome")