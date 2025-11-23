s = input("Enter string: ")
k = int(input("Enter length K: "))

# Find smallest subsequence
smallest = ""
remaining = k
start = 0

for i in range(k):
    min_char = None
    min_pos = -1
    chars_needed = remaining
    
    for j in range(start, len(s) - chars_needed + 1):
        if min_char is None or s[j] < min_char:
            min_char = s[j]
            min_pos = j
    
    smallest += min_char
    start = min_pos + 1
    remaining -= 1

# Find largest subsequence
largest = ""
remaining = k
start = 0

for i in range(k):
    max_char = None
    max_pos = -1
    chars_needed = remaining
    
    for j in range(start, len(s) - chars_needed + 1):
        if max_char is None or s[j] > max_char:
            max_char = s[j]
            max_pos = j
    
    largest += max_char
    start = max_pos + 1
    remaining -= 1

print(f"Smallest: {smallest}")
print(f"Largest: {largest}")