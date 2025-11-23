s = input("Enter string: ")

stack = []
max_depth = 0
current_depth = 0
is_valid = True

bracket_pairs = {')': '(', ']': '[', '}': '{'}

for char in s:
    if char in '([{':
        stack.append(char)
        current_depth += 1
        max_depth = max(max_depth, current_depth)
    elif char in ')]}':
        if len(stack) == 0:
            is_valid = False
            break
        if stack[-1] == bracket_pairs[char]:
            stack.pop()
            current_depth -= 1
        else:
            is_valid = False
            break

if len(stack) != 0:
    is_valid = False

if is_valid:
    print("Valid")
    print(f"Max Depth: {max_depth}")
else:
    print("Invalid")