s = input("Enter string: ")

# Function to expand around center
def expand_around_center(s, left, right):
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    return s[left + 1:right]

# Find longest palindrome
longest = ""
for i in range(len(s)):
    # Odd length palindromes
    palindrome1 = expand_around_center(s, i, i)
    if len(palindrome1) > len(longest):
        longest = palindrome1
    
    # Even length palindromes
    palindrome2 = expand_around_center(s, i, i + 1)
    if len(palindrome2) > len(longest):
        longest = palindrome2

# Count all distinct palindromic substrings
palindromes = set()
for i in range(len(s)):
    for j in range(i, len(s)):
        substring = s[i:j + 1]
        if substring == substring[::-1]:
            palindromes.add(substring)

print(longest)
print(f"Length: {len(longest)}")
print(f"Total palindromic substrings: {len(palindromes)}")