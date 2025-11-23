s = input("Enter the string: ")
vowels = "aeiou"
count = 0

for i in range(len(s) - 1):
    curr_is_vowel = s[i] in vowels
    next_is_vowel = s[i + 1] in vowels
    
    if curr_is_vowel != next_is_vowel:
        count += 1

print(f"Alternating pairs: {count}")