s = input("Enter a string: ")
s_lower = s.lower()
is_isogram = True

for i in range(len(s_lower)):
    for j in range(i + 1, len(s_lower)):
        if s_lower[i] == s_lower[j]:
            is_isogram = False
            break
    if not is_isogram:
        break

if is_isogram:
    print("Output: Isogram")
else:
    print("Output: Not an isogram")